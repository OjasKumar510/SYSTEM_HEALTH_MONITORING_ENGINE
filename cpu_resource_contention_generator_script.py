import threading
import pandas as pd
import psutil
import psutil
import time
import pandas as pd
import os
def run_collector(stop_flag,path):
    #path of the file 
    #path="training_testing dataset.csv"
    dics_data={}
    list_attr=['vm_total','vm_percent','vm_used','vm_free','svm_total','svm_percent','svm_used','svm_free','disk_totals','disk_used','disk_free','disk_percent','disk_read_count','disk_write_count','disk_read_bytes','disk_write_bytes','context_switches','hardware_interrupts','software_interrupts','user_mode_percent','system_mode_percent','idle_percent']
    for i in list_attr:
        dics_data.update({i:[]})
    def add_to_list(src,dst):
        for i in src:
            dst.append(i)
        return dst
    def collect_metrics(dics_data,list_attr):
        print("hello2")
        vm=psutil.virtual_memory()
        sm=psutil.swap_memory()
        list_vals=[]
        vms=[vm.total,vm.percent,vm.used,vm.free]
        sms=[sm.total,sm.percent,sm.used,sm.free]
        list_vals=add_to_list(vms,list_vals)
        list_vals=add_to_list(sms,list_vals)
        list_temp=[0,0,0,0]
        for i in psutil.disk_partitions(all=False):
            try:
                print('hello3')
                du = psutil.disk_usage(i.mountpoint)
                """
                total_bytes += du.total
                used_bytes += du.used
                free_bytes += du.free
                weighted_pct_sum += du.percent * du.total
                """
                vals=[du.total,du.used,du.free,du.percent*du.total]
                for j in range(len(vals)):
                    list_temp[j]+=vals[j]
            except PermissionError:
                continue
        if list_temp[0]>0:
            list_temp[3]/=list_temp[0]
        list_vals=add_to_list(list_temp,list_vals)
        dio = psutil.disk_io_counters(perdisk=False)
        dios=[dio.read_count if dio else 0,dio.write_count if dio else 0,dio.read_bytes if dio else 0,dio.write_bytes if dio else 0]
        list_vals=add_to_list(dios,list_vals)
        cstats = psutil.cpu_stats()
        cstatss=[cstats.ctx_switches,cstats.interrupts,cstats.soft_interrupts]
        ctimes = psutil.cpu_times_percent(interval=None)
        ctimess=[ctimes.user,ctimes.system,ctimes.idle]
        list_vals=add_to_list(cstatss,list_vals)
        list_vals=add_to_list(ctimess,list_vals)
        """
           {
        #"timestamp": time.time(),
        "vm_total": vm.total,
        "vm_percent": vm.percent,
        "vm_used": vm.used,
        "vm_free": vm.free,
        "svm_total": sm.total,
        "svm_percent": sm.percent,
        "svm_used": sm.used,
        "svm_free": sm.free,
        "disk_totals": total_bytes,
        "disk_used": used_bytes,
        "disk_free": free_bytes,
        "disk_percent": disk_percent,
        "disk_read_count": dio.read_count if dio else 0,
        "disk_write_count": dio.write_count if dio else 0,
        "disk_read_bytes": dio.read_bytes if dio else 0,
        "disk_write_bytes": dio.write_bytes if dio else 0,
        "context_switches": cstats.ctx_switches,
        "hardware_interrupts": cstats.interrupts,
        "software_interrupts": cstats.soft_interrupts,
        "user_mode_percent": ctimes.user,
        "system_mode_percent": ctimes.system,
        "idle_percent": ctimes.idle,
    }
    """
        for i in range(len(list_attr)):
            #print('hello4')
            dics_data[list_attr[i]].append(list_vals[i])
        return dics_data
    #end_time=1500
    #current_time=time.monotonic()
    count=0
    while(not stop_flag.is_set()):
        print(count+1)
        count=count+1
        print("hello1")
        if(stop_flag.is_set()):
            break
        dics_data=collect_metrics(dics_data,list_attr)
        print("   ")
        print("  outside hello3 ")
        time.sleep(2)
    df=pd.DataFrame(dics_data)
    val=df.to_csv(path)
    #return dics_data




def starter_thread(t,stop_flag):
    stop_flag.wait()
    t.start()



def mimic_contention(read_lock,list_read_buffer):
    with read_lock:
        count=0
        for i in range(len(list_read_buffer)):
            count=i
        #print("read completed")
def run_contention(stop_flag):
    
    print("inside thread1 first line")
    read_lock=threading.Lock()
    print("second line")
    list_read_buffer=[]
    stop_flg_start=threading.Event()
    print("third line")
    for i in range(1000000):
        list_read_buffer.append(i)
    print("4th line")
    list_vas=[]
    list_start=[]
    count=0
    #change in bottom :
    
    
    for i in range(10000):
        #print("inside contention creating mimic contention threads")
        t1=threading.Thread(target=mimic_contention,args=(read_lock,list_read_buffer))
        t2=threading.Thread(target=starter_thread,args=(t1,stop_flg_start))
        t2.start()
        list_vas.append(t1)
        list_start.append(t2)
    stop_flg_start.set()
    count=0
    list_stopped=[]
    while(count<len(list_vas)):
        #print("inside the running threads")
        for i in range(len(list_vas)):
            if(not list_vas[i].is_alive() and not (i in list_stopped)):
                if(list_start[i].is_alive()):
                    list_start[i].close()
                list_stopped.append(i)
                count=len(list_stopped)
        if(not stop_flag.is_set() and count>=5000):
            stop_flag.set()





def mimic_memory_exhaustion(fl):
    with open(fl,'w') as fs:
        valss=fs.write("hello my name is ojas How are you")
    """
    if os.path.exists(fl):
        os.remove(fl)
    """
def run_contention2(stop_flag):
    list_paths=[]
    init_path="file_memory_exhaustion"
    print("inside the run_contention")
    for i in range(10000):
        list_paths.append(init_path+str(i))
        #with open(init_path+str(i),'w') as fs:
            #fs.write("hello h")
    print("file generation completed")
    list_vas=[]
    list_stopped=[]
    stop_flg_start=threading.Event()
    """
    for i in range(10001):
        fls=init_path+str(i)
        if os.path.exists(fls):
            os.remove(fls)
    """
    #stop_flag.set()
    list_start=[]
    for i in range(10000):
        temp=threading.Thread(target=mimic_memory_exhaustion,args=(list_paths[i],))
        temp_start=threading.Thread(target=starter_thread,args=(temp,stop_flg_start))
        temp_start.start()
        list_start.append(temp_start)
        list_vas.append(temp)
    stop_flg_start.set()
    count=0
    stat=True
    while(count<len(list_start)):
        for i in list_start:
            if not i.is_alive():
                count+=1
    count=0
    while(count<10000):
        for i in range(10000):
            if(not list_vas[i].is_alive() and not(i in list_stopped) and not list_start[i].is_alive()):
                list_stopped.append(i)
                count=len(list_stopped)
            if(count>=500 and not stop_flag.is_set()):
                stop_flag.set()
    print(list_stopped)




def run_contention3(stop_flag):
    count=1024
    size=10000*1024
    byte=(b"a")*size
    with open("hello_file",'wb') as p:
        for i in range(count):
            p.write(byte)
            if(i>=650 and not stop_flag.is_set()):
                stop_flag.set()
    if os.path.exists("hello_file"):
        os.remove("hello_file")





def run_scenario():
    """
    stop_flag1=threading.Event()
    path1="dataset_lock_contention"
    t1=threading.Thread(target=run_contention,args=(stop_flag1,))
    #print("end of t1 declaration")
    t2=threading.Thread(target=run_collector,args=(stop_flag1,path1))
    #print("t1 thread")
    t1.start()
    #print("t2 thread")
    t2.start()
    #print("end of t1 thread start")
    if t2.is_alive():
        t2.join()
    if t1.is_alive():
        t1.join()
    """
    """
    path2="dataset_memory_exhaustion"
    stop_flag2=threading.Event()
    t1=threading.Thread(target=run_contention2,args=(stop_flag2,))
    t2=threading.Thread(target=run_collector,args=(stop_flag2,path2))
    t1.start()
    t2.start()
    if t2.is_alive():
        t2.join()
    if t1.is_alive():
        t1.join()
    for i in range(10000):
        init_path="file_memory_exhaustion"
        if os.path.exists(init_path+str(i)):
            print(i,end=" ")
            os.remove(init_path+str(i))
    """
    stop_flag3=threading.Event()
    path3="dataset_disk_exhaustion"
    t1=threading.Thread(target=run_contention3,args=(stop_flag3,))
    t2=threading.Thread(target=run_collector,args=(stop_flag3,path3))
    t1.start()
    t2.start()
    if t2.is_alive():
        t2.join()
    if t1.is_alive():
        t1.join()
if __name__=="__main__":
    run_scenario()