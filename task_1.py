import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    # Создание геттера для получения названия товара
    @property
    def name_items(self):
        return self.__name_items
    
    # Создание геттера для получения количества товара
    @property
    def number_items(self):
        return self.__number_items
    
    # Метод для добавления товара в чек
    def add_item_to_cheque (self, name):
            # Проверяем длинну товара, и если она не соответсвует условию выводим исключение
            if len(name) == 0 or len(name) > 40:
                raise ValueError ("Нельзя добавить товар, если в его названии нет символов или их больше 40")
            # Проверяем есть ли товар в списке, и если нет выводим исключение
            if name not in self.__item_price:
                raise NameError ("Позиция отсутствует в товарном справочнике")

            self.__name_items.append(name)
            self.__number_items += 1

    # Метод для удаление товара из чека
    def delete_item_from_check (self, name):
         # Проверяем есть ли товар в списке, и если нет выводим исключение
        if name not in self.__name_items:
            raise NameError ("Позиция отсутствует в чеке")
        self.__name_items.remove(name)
        self.__number_items -= 1
    # Метод для подсчета общей стоимости
    def check_amount(self):
        total = []
        # Добавляем цены в список
        for item in self.__name_items:
            total.append(self.__item_price[item])
        
        amount = sum(total)
        # Проверяем количество товаров в чеке, и если их больше возвращаем сумму со скидкой 10%
        if self.__number_items > 10:
            amount *= 0.9
            
        return amount
    
    # Метод для расчтеа НДС со ставкой 20%
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)

        for item in twenty_percent_tax:
            total.append(self.__item_price[item])

        total_tax_sum = sum(total) * 0.2

        if self.__number_items > 10:
            total_tax_sum *= 0.9
        
        return total_tax_sum

    # Метод для расчтеа НДС со ставкой 10%
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)

        for item in ten_percent_tax:
            total.append(self.__item_price[item])

        total_tax_sum = sum(total) * 0.1

        if self.__number_items > 10:
            total_tax_sum *= 0.9
        
        return total_tax_sum

    # Метод для подсчета общей суммы налога
    def total_tax(self):
        return self.twenty_percent_tax_calculation() + self.ten_percent_tax_calculation()
    
    # Статический метод для возврата номера телефона 
    @staticmethod
    def get_telephone_number(telephone_number):
        if not isinstance(telephone_number, int):
            raise ValueError ("Необходимо ввести цифры")
        if len(str(telephone_number)) > 10:
            raise ValueError ('Необходимо ввести 10 цифр после "+7"') 
        return f'+7{telephone_number}'

    # Статический метод для возврата даты покупки
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
            ['часы', lambda x: x.hour],
            ['минуты', lambda x: x.minute],
            ['день', lambda x: x.day],
            ['месяц', lambda x: x.month],
            ['год', lambda x: x.year]
        ]
        for time, func in date:
            date_and_time.append(f"{time}: {func(now)}")
        return date_and_time
    
 # Статический метод для возврата даты и время покупки 
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        now = datetime.datetime.now()
        date = [
    ['часы', lambda x: x.hour],
    ['минуты', lambda x: x.minute],
    ['день', lambda x: x.day],
    ['месяц', lambda x: x.month],
    ['год', lambda x: x.year]
]