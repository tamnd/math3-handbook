---
title: "Máy RAM theo từ"
source: content/D12-algorithms/01-ram-amortized/01-amz-ram.md
source_hash: "a0f52f34"
translator: agent
reviewed_by: ""
---

Hãy đếm các bước của một vòng lặp ngắn. Để cộng các số $a[1], \dots, a[n]$, đặt $s = 0$, rồi với $i = 1, \dots, n$ đọc $a[i]$ và cộng nó vào $s$. Mỗi lượt đọc một số, cộng nó, tăng $i$ và so sánh $i$ với $n$. Đó là bốn bước, nên vòng lặp tốn khoảng $4n$ bước. Nhưng một bước của máy tính có đơn giản như vậy không? Máy có thể cộng hai số với kích thước bất kỳ trong một bước không? Câu trả lời phụ thuộc vào một mô hình của máy, và mục này cố định một mô hình.

## Thuật toán và mô hình

Một thuật toán là một danh sách hữu hạn các chỉ dẫn chính xác. Nó nhận một đầu vào, thực hiện các chỉ dẫn lần lượt từng cái một, dừng sau hữu hạn chỉ dẫn, và cho một đầu ra. D1 đo thời gian chạy của một thuật toán bằng số bước của nó trong trường hợp xấu nhất (@def:running-time), nhưng không nói một bước là gì. Một bước phải là một thao tác mà một máy tính thật thực hiện trong một thời gian cố định, bất kể đầu vào là gì.

::: definition def:amz-word-ram (Máy RAM theo từ)
Cho $w \geq 1$ là một số nguyên, gọi là kích thước từ. **Máy RAM theo từ** có một bộ nhớ gồm các từ $M[0], M[1], M[2], \dots$ và một số cố định các thanh ghi, và mỗi từ và mỗi thanh ghi chứa một số nguyên từ 0 đến $2^w - 1$. Trong một bước, máy thực hiện một trong các thao tác sau:

1. đọc từ $M[j]$ vào một thanh ghi, hoặc ghi một thanh ghi vào $M[j]$, trong đó địa chỉ $j$ nằm trong một thanh ghi;
2. cộng, trừ, nhân hoặc chia có dư hai thanh ghi, so sánh chúng, hoặc kết hợp chúng theo từng bit;
3. nhảy tới một chỉ dẫn khác của chương trình, nếu một phép so sánh đúng hoặc trong mọi trường hợp.

Một đầu vào có kích thước $n$ chiếm $n$ từ, và ta giả sử $w \geq \log_2 n$. Chi phí của một lần chạy là số bước của nó.
:::

::: lean def:amz-word-ram
:::

@fig:amz-ram cho thấy cái máy này. Một mảng $a[1..n]$ chiếm các từ có địa chỉ liên tiếp từ một địa chỉ đầu $b$ trở đi, nên $a[i]$ nằm ở địa chỉ $b + i - 1$. Một phép cộng cho địa chỉ, và một lần đọc cho $a[i]$. Đây là sự truy cập ngẫu nhiên đã đặt tên cho mô hình: đọc mỗi từ đều tốn như nhau, dù nó nằm ở đâu.

::: figure fig:amz-ram {fig=d12-amz-ram width=0.9}
Máy RAM theo từ. Bộ xử lý có vài thanh ghi và thực hiện các thao tác của một bước. Bộ nhớ là một hàng các từ $w$ bit với các địa chỉ 0, 1, 2, v.v. Ở đây mảng $a[1..5]$ bắt đầu tại địa chỉ 100, và một bước đọc $a[3]$ từ địa chỉ 102 vào thanh ghi $r_3$.
:::

Điều kiện $w \geq \log_2 n$ nói rằng một từ có thể chứa địa chỉ của mỗi phần tử của đầu vào. Không có điều kiện này, máy thậm chí không thể tới phần tử cuối cùng trong một bước. Một máy tính thật có $w = 64$, lớn hơn $\log_2 n$ với mọi đầu vào vừa trong một bộ nhớ.

::: pitfall pit:amz-huge-words (Các từ có kích thước không giới hạn)
Nếu một từ có thể chứa một số nguyên với kích thước bất kỳ thì mô hình sẽ quá mạnh. Bắt đầu với $x = 2$ và bình phương $x$ ở mỗi bước. Sau $k$ bước, $x = 2^{2^k}$, một số có $2^k + 1$ bit. Không máy tính thật nào làm được điều đó trong $k$ bước. Cận trên $w$ cấm điều này: một tích không vừa trong $w$ bit phải được tính theo từng mảnh, với chi phí tăng theo độ dài của nó.
:::

## Thời gian chạy được làm cho chính xác

Thời gian chạy $T(n)$ của D1 giờ là một hàm xác định: số bước lớn nhất của máy RAM theo từ trên mọi đầu vào có kích thước $n$. Số đếm chính xác vẫn phụ thuộc vào các lựa chọn nhỏ, chẳng hạn $i \leftarrow i + 1$ và phép thử $i \leq n$ là một bước hay hai bước. Các lựa chọn này thay đổi số đếm nhiều nhất một thừa số hằng. Vậy một cận như $T(n) = O(n)$ hay $T(n) = \Theta(n \log n)$ không phụ thuộc vào chúng, và ta phát biểu phần lớn các chi phí ở dạng này. Ví dụ, phép tính tổng ở đoạn đầu tiên tốn $\Theta(n)$ bước, và tìm kiếm nhị phân tốn $O(\log n)$ bước theo @prop:asy-binary-search.

Một số mục chỉ đếm một loại thao tác, như các phép so sánh của một thuật toán sắp xếp hay các bit mà một bộ đếm lật. Khi đó số đếm này là một cận dưới cho số bước, và thường là một phần hằng số của nó.

## Mô hình bit

Các số nguyên của máy RAM theo từ có nhiều nhất $w$ bit. Một số nguyên có $m$ bit chiếm $\lceil m/w \rceil$ từ, và phép tính số học trên các số nguyên như vậy được làm theo từng từ. Với phép tính số học trên các số lớn, ta đếm các thao tác trên từng bit thay vào đó, như ở trường phổ thông. Trong mô hình bit này, phương pháp học ở trường cộng hai số $m$ bit với $O(m)$ thao tác bit và nhân chúng với $O(m^2)$ thao tác bit. Chương 3 nhân chúng nhanh hơn. Cuốn sách này nói rõ khi nó dùng mô hình bit.

## Mã giả

Các thuật toán của cuốn sách này được viết theo dạng của D1, theo các dòng đánh số. Dòng chữ “đặt $x = y$” gán cho biến $x$ giá trị $y$, và các dòng mà một vòng lặp lặp lại được thụt lề. Trong mã giả, các mảng được đánh chỉ số từ 1, nên $a[1..n]$ có các phần tử $a[1], \dots, a[n]$. Các chương trình Go đánh chỉ số chúng từ 0, như Go làm. Mỗi dòng mã giả tốn $O(1)$ bước, trừ khi nó gọi một thuật toán khác hoặc lặp trên một khoảng. Mỗi chương trình Go của chương có một trường hay một kết quả `Steps` đếm các bước của nó, để các phép thử có thể so sánh chi phí đếm được với cận đã chứng minh.

::: check chk:amz-ram
1. Trong phép tính tổng ở đoạn đầu tiên, thêm một bước tính địa chỉ của $a[i]$ trước mỗi lần đọc, và hai bước đặt $s$ và $i$ lúc bắt đầu. Phép tính tổng tốn bao nhiêu bước?
2. Một mảng $a[1..n]$ gồm các phần tử chiếm 2 từ bắt đầu tại địa chỉ $b$. Phần tử $a[i]$ bắt đầu tại địa chỉ nào?
3. Vì sao máy RAM theo từ với $w = \log_2 n$ không cho phép mẹo bình phương của @pit:amz-huge-words được lâu?
:::
