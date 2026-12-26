
# очковая задача на сумму двух свзяных списков

class ListNode:                                                         # конструктор класса список
    def __init__(self, val=0, next=None):
        self.val = val # заначение
        self.next = next # указатель на следующий элемент списка


class Solution:
    def addTwoNumbers(self, l1, l2):

        dummy = ListNode(0) #  создаем фиктивный элемент нулевой как бы инициализаируем список резальтата нулем
        current = dummy # указатель на созданный список
        carry = 0  # перенос в следующий разряд пока он ноль

        while l1 or l2 or carry:  # идем по каладываемым спсикам
            # Выполняем цикл, пока:
            # существует узел первого списка
            # ИЛИ существует узел второго списка
            # ИЛИ остался перенос в следующий разряд

            # Если узел первого списка существует,
            # получаем его значение, иначе берем 0
            x = l1.val if l1 else 0  #
            # аналогия для второго сообрази валенок))
            y = l2.val if l2 else 0  #

            total = x + y + carry  # скадываем
            digit = total % 10  # последняя цифра суммы
            carry = total // 10  #

            current.next = ListNode(digit)  #
            current = current.next  #

            if l1:
                l1 = l1.next  #

            if l2:
                l2 = l2.next  #

        return dummy.next  #


# Создаем первый список [2, 4, 3]
l1 = ListNode(2)
l1.next = ListNode(4)
l1.next.next = ListNode(3)

# Создаем второй список [5, 6, 4]
l2 = ListNode(5)
l2.next = ListNode(6)
l2.next.next = ListNode(4)

# Создаем экземпляр класса
solution = Solution()

# Вызываем метод сложения
result = solution.addTwoNumbers(l1, l2)

# Выводим результат
while result:
    print(result.val, end=" ")
    result = result.next