import psutil
import time
import pandas as pd
def run_collector():
    #path of the file 
    path="training,testing dataset"
    dics_data={}
    list_attr=['vm_total','vm_percent','vm_used','vm_free','svm_total','svm_percent','svm_used','svm_free','disk_totals','disk_used','disk_free','disk_percent','disk_read_count','disk_write_count','disk_read_bytes','disk_write_bytes','context_switches','hardware_interrupts','software_interrupts','user_mode_percent','system_mode_percent','idle_percent']
    for i in list_attr:
        dics_data.update({i:[]})
    def add_to_list(src,dst):
        for i in src:
            dst.append(i)
        return dst
    def collect_metrics(dics_data,list_attr):
        vm=psutil.virtual_memory()
        sm=psutil.swap_memory()
        list_vals=[]
        list_vals=add_to_list(vm,list_vals)
        list_vals=add_to_list(sm,list_vals)
        list_temp=[0,0,0,0]
        for i in psutil.disk_partitions(all=False):
            try:
                du = psutil.disk_usage(i.mountpoint)
                vals=[du.total,du.used,du.free,du.percent*du.total]
                for j in range(len(vals)):
                    list_temp[j]+=vals[j]
            except PermissionError:
                continue
        if list_temp[0]>0:
            list_temp[3]/=list_temp[0]
        list_vals=add_to_list(list_temp,list_vals)
        dio = psutil.disk_io_counters(perdisk=False)
        list_vals=add_to_list(dio,list_vals)
        cstats = psutil.cpu_stats()
        ctimes = psutil.cpu_times_percent(interval=None)
        list_vals=add_to_list(cstats,list_vals)
        list_vals=add_to_list(ctimes,list_vals)
        for i in range(len(list_attr)):
            dics_data[list_attr[i]].append(list_vals[i])
        return dics_data
    end_time=3000
    current_time=time.time()
    while(time.time()-current_time<end_time):
        time.sleep(5)
        dics_data=collect_metrics(dics_data,list_attr)
    df=pd.DataFrame(dics_data)
    val=df.to_csv(path)
if __name__=="__main__":
    run_collector()
