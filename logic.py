def schedule_with_preemption(jobs):
    if not jobs:
        return []

    # Tạo dòng thời gian 1440 phút (24 giờ)
    timeline = [None] * 1440 

    # Sắp xếp việc ngắn hơn vẽ sau để "ghi đè" và cắt việc dài hơn
    sorted_jobs = sorted(jobs, key=lambda x: (x.end_minutes - x.start_minutes), reverse=True)

    for job in sorted_jobs:
        for m in range(job.start_minutes, job.end_minutes):
            timeline[m] = job.name

    result = []
    start_m = -1
    current_name = None

    # Quét dòng thời gian để tìm các đoạn đã bị tách
    for i in range(1440):
        if timeline[i] != current_name:
            if current_name is not None:
                from models import Job
                result.append({
                    'name': current_name,
                    'start': Job.format_time(start_m),
                    'end': Job.format_time(i)
                })
            current_name = timeline[i]
            start_m = i
            
    return result