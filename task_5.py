class TestCase:
    def __init__(self):
      
          self.steps={} #создаем словрь для хранения тест-кейсов
          self.result=None #создаем переменную для Ожидаемого результата
    def set_step(self,step_number,step_text): 
      self.steps[step_number]=step_text #добавляем ключ(номер шага) и значение(сам шаг) в словарь
    def delete_step(self,step_number): 
      self.steps.pop(step_number,None) #удаляем ключ(номер шага) и значение(сам шаг) из словаря
    def set_result(self,result): 
       self.result=result #добавляем ожидаемый результат
    def get_test_case(self): #выводим готовый тест-кейс
       print({
            'Шаги': self.steps,
            'Ожидаемый результат': self.result
        })
   

test_case_1 = TestCase()
test_case_1.set_step(1, 'Перейти на сайт')
test_case_1.set_step(3, 'Перейти в раздел Товары')
test_case_1.delete_step(3)
test_case_1.set_step(2, 'Перейти в раздел Товары')
test_case_1.set_step(3, 'Нажать кнопку «В корзину» у первого товара')
test_case_1.set_result('Товар окажется в корзине')
test_case_1.get_test_case()

test_case_2 = TestCase()
test_case_2.set_step(1, 'Перейти на сайт')
test_case_2.set_step(2, 'Перейти в раздел Корзина')
test_case_2.set_step(3, 'Нажать кнопку "Удалить"')
test_case_2.set_result('Товар удален из корзины')
test_case_2.get_test_case()