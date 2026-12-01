import psutil
import time
import pandas as pd
def run_collector():
    #path of the file 
    path="training_testing dataset.csv"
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
    end_time=1500
    current_time=time.monotonic()
    count=0
    while(time.monotonic()-current_time<end_time):
        time.sleep(5)
        print(count+1)
        count=count+1
        print("hello1")
        dics_data=collect_metrics(dics_data,list_attr)
        print("   ")
        print("   ")
    df=pd.DataFrame(dics_data)
    val=df.to_csv(path)
if __name__=="__main__":
    run_collector()
