class Solution(object):
    def reorderList(self, head):
        if head is None or head.next is None :
            return
        #find the first middle
        slow = head
        fast = head

        while fast.next is not None and fast.next.next is not None :
            slow = slow.next
            fast = fast.next.next

        #split the list
        second = slow.next
        slow.next = None

        #Reverse the second half
        prev = None
        current = second
        while current is not None :
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        #Merge both halves
        first = head
        second = prev

        while second is not None :
            #save the next nodes
            first_next = first.next
            second_next = second.next

            #link nodes
            first.next = second
            second.next = first_next

            #update pointers
            first = first_next
            second = second_next