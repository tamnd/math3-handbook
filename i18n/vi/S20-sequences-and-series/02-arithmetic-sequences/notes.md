---
title: Ghi chú
source: content/S20-sequences-and-series/02-arithmetic-sequences/notes.md
source_hash: "e70b300a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuộn giấy cói Rhind, một cuộn sách bài toán cổ của Ai Cập, đã dùng cấp số cộng. Bài toán 40 của nó yêu cầu chia 100 ổ bánh mì cho 5 người. Các phần phải lập thành một cấp số cộng, và một phần bảy của ba phần lớn nhất phải bằng hai phần nhỏ nhất. Người chép sách trước hết thử công sai $5\frac12$, với các phần $23, 17\frac12, 12, 6\frac12, 1$. Các phần này thỏa mãn điều kiện, nhưng tổng của chúng là 60, nên người chép sách nhân chúng lên để được tổng 100 [@chace1927, p. 84]. Bạn có thể kiểm tra rằng các phần là $1\frac23, 10\frac56, 20, 29\frac16, 38\frac13$, với công sai $9\frac16$.

@exr:ari-primes chỉ ra rằng một cấp số cộng gồm các số tự nhiên với $d \ge 1$ không thể chỉ chứa các số nguyên tố. Nhưng nó có thể chứa vô số số nguyên tố. Năm 1837, Dirichlet chứng minh rằng nếu số hạng đầu và công sai là các số tự nhiên không có ước chung, thì dãy số chứa vô số số nguyên tố [@dirichlet1837]. Chẳng hạn, $3, 7, 11, 15, \dots$ chứa vô số số nguyên tố. Theo chiều ngược lại, Ben Green và Terence Tao chứng minh rằng với mọi độ dài $k$ đều có $k$ số nguyên tố lập thành một cấp số cộng [@greentao2008]. Bài báo của họ ra đời năm 2008.

## Kiến thức này dẫn tới đâu

Chương 3 cộng các số hạng của một cấp số cộng, bằng các cặp của @prop:ari-pairs. Chương 4 nghiên cứu các dãy số có cùng một thừa số ở mỗi bước, và Chương 7 nghiên cứu các dãy số cho bởi một quy tắc từ số hạng đứng trước, như $a_{n+1} = a_n + d$. Chương 8 chứng minh các điều đúng với mọi $n$ bằng quy nạp. Chứng minh của @prop:ari-nth là một ví dụ đầu tiên của cách lập luận này.

Trong S21 Đếm và xác suất, lỗi lệch một quay trở lại khi bạn đếm các danh sách và các cách sắp xếp. Các số có cùng số dư dẫn tới số học của các số dư, mà các tập sau về lý thuyết số nghiên cứu. Gelfand và Shen [@gelfand1993] cùng Rusczyk và Crawford [@rusczyk2008] cho thêm nhiều bài toán về cấp số cộng.
