from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    code = models.CharField(max_length=20, blank=True, verbose_name='Код')
    
    class Meta:
        verbose_name = 'Кафедра'
        verbose_name_plural = 'Кафедры'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Position(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    
    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class AcademicDegree(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    
    class Meta:
        verbose_name = 'Учёная степень'
        verbose_name_plural = 'Учёные степени'
    
    def __str__(self):
        return self.name

class AcademicTitle(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    
    class Meta:
        verbose_name = 'Учёное звание'
        verbose_name_plural = 'Учёные звания'
    
    def __str__(self):
        return self.name

class Discipline(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название')
    code = models.CharField(max_length=20, blank=True, verbose_name='Код')
    
    class Meta:
        verbose_name = 'Дисциплина'
        verbose_name_plural = 'Дисциплины'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class LessonType(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    
    class Meta:
        verbose_name = 'Вид занятия'
        verbose_name_plural = 'Виды занятий'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class StudyGroup(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    code = models.CharField(max_length=20, blank=True, verbose_name='Код')
    
    class Meta:
        verbose_name = 'Учебная группа'
        verbose_name_plural = 'Учебные группы'
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Teacher(models.Model):
    last_name = models.CharField(max_length=100, verbose_name='Фамилия')
    first_name = models.CharField(max_length=100, verbose_name='Имя')
    middle_name = models.CharField(max_length=100, blank=True, verbose_name='Отчество')
    position = models.ForeignKey(Position, on_delete=models.PROTECT, verbose_name='Должность')
    department = models.ForeignKey(Department, on_delete=models.PROTECT, verbose_name='Кафедра')
    academic_degree = models.ForeignKey(AcademicDegree, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Учёная степень')
    academic_title = models.ForeignKey(AcademicTitle, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Учёное звание')
    rate = models.DecimalField(max_digits=3, decimal_places=2, default=1.0, verbose_name='Ставка')
    email = models.EmailField(blank=True, verbose_name='Email')
    phone = models.CharField(max_length=20, blank=True, verbose_name='Телефон')
    
    class Meta:
        verbose_name = 'Преподаватель'
        verbose_name_plural = 'Преподаватели'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}".strip()
    
    def get_full_name(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}".strip()
    
    def get_academic_degree_display(self):
        return self.academic_degree.name if self.academic_degree else '—'
    
    def get_academic_title_display(self):
        return self.academic_title.name if self.academic_title else '—'
    
    def get_total_hours(self):
        return self.workloads.aggregate(total=models.Sum('hours'))['total'] or 0
    
    def get_max_hours(self):
        return int(900 * float(self.rate))
    
    def get_load_percentage(self):
        max_hours = self.get_max_hours()
        if max_hours == 0:
            return 0
        total = self.get_total_hours()
        return round((total / max_hours) * 100)
    
    def is_overloaded(self):
        return self.get_load_percentage() > 100
    
    def is_underloaded(self):
        return self.get_load_percentage() < 80

class Workload(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='workloads', verbose_name='Преподаватель')
    discipline = models.ForeignKey(Discipline, on_delete=models.PROTECT, verbose_name='Дисциплина')
    lesson_type = models.ForeignKey(LessonType, on_delete=models.PROTECT, verbose_name='Вид занятия')
    study_group = models.ForeignKey(StudyGroup, on_delete=models.PROTECT, verbose_name='Группа')
    hours = models.PositiveIntegerField(verbose_name='Количество часов')
    semester = models.PositiveIntegerField(verbose_name='Семестр')
    academic_year = models.CharField(max_length=9, verbose_name='Учебный год')
    
    class Meta:
        verbose_name = 'Учебная нагрузка'
        verbose_name_plural = 'Учебные нагрузки'
        ordering = ['-academic_year', 'semester', 'teacher__last_name']
    
    def __str__(self):
        return f"{self.teacher} — {self.discipline} ({self.hours} ч.)"