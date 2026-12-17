---
title: "Ký hiệu của một tổng"
source: content/S20-sequences-and-series/06-sigma-notation/01-sig-symbol.md
source_hash: "c5bb81e5"
translator: agent
reviewed_by: ""
---

Chữ cái Hy Lạp viết hoa $\Sigma$, sigma, là chữ S của tiếng Hy Lạp. Chữ S là chữ đầu của “sum”, nghĩa là tổng. Mục này giải thích ký hiệu hoạt động như thế nào và cách đọc nó thành lời.

## Các phần của ký hiệu

::: definition def:sig-sigma (Ký hiệu tổng sigma)
Cho $a_1, a_2, a_3, \dots$ là một dãy số, và cho $m \le n$ là các số tự nhiên. Ta viết
$$ \sum_{k=m}^{n} a_k = a_m + a_{m+1} + a_{m+2} + \dots + a_n. $$
Cách viết một tổng như thế này là **ký hiệu tổng sigma**. Chữ $k$ là **chỉ số lấy tổng**. Số $m$ ở dưới ký hiệu là cận dưới, và số $n$ ở trên ký hiệu là cận trên.
:::

Đọc $\sum_{k=1}^{20} k^2$ là “tổng của $k^2$ với $k$ từ 1 đến 20”. @fig:sig-parts gọi tên các phần. Để tính tổng, cho $k$ lần lượt nhận các giá trị $m, m + 1, m + 2, \dots, n$. Với mỗi giá trị, tính số hạng. Sau đó cộng tất cả các số hạng lại.

::: figure fig:sig-parts {fig=s20-sig-parts width=0.65}
Các phần của $\sum_{k=1}^{6} (2k - 1)$. Chỉ số $k$ bắt đầu ở cận dưới 1 và dừng ở cận trên 6. Quy tắc $2k - 1$ cho số hạng ứng với mỗi $k$.
:::

::: example ex:sig-read (Viết ra và cộng lại)
(a) $\displaystyle\sum_{k=1}^{6} (2k - 1)$. Với $k = 1, 2, \dots, 6$, các số hạng là $1, 3, 5, 7, 9, 11$. Tổng bằng 36.

(b) $\displaystyle\sum_{k=3}^{7} k^2 = 9 + 16 + 25 + 36 + 49 = 135$. Ở đây $k$ bắt đầu từ 3, không phải từ 1.

(c) $\displaystyle\sum_{j=0}^{4} 3^j = 1 + 3 + 9 + 27 + 81 = 121$. Chỉ số là $j$, và nó bắt đầu từ 0. Nhớ rằng $3^0 = 1$.

(d) $\displaystyle\sum_{k=1}^{4} \frac{1}{k} = 1 + \frac12 + \frac13 + \frac14 = \frac{25}{12}$.
:::

@fig:sig-unfold biểu diễn cách làm của phần (b) như một cỗ máy. Chỉ số chạy qua các giá trị của nó ở hàng trên. Quy tắc của số hạng biến mỗi giá trị thành một số hạng ở hàng dưới. Ký hiệu cộng hàng dưới lại. Quy tắc này là [[nth-term|công thức của số hạng thứ n]] ở Chương 1, với chữ $k$ thay cho $n$.

::: figure fig:sig-unfold {fig=s20-sig-unfold width=0.7}
Cách tính $\sum_{k=3}^{7} k^2$. Chỉ số nhận các giá trị từ 3 đến 7, quy tắc $k^2$ biến mỗi giá trị thành một số hạng, và ký hiệu cộng năm số hạng được 135.
:::

## Chỉ số là một chữ câm

Chữ dùng làm chỉ số không quan trọng. Các tổng $\sum_{k=1}^{4} k^2$ và $\sum_{j=1}^{4} j^2$ đều có nghĩa là $1 + 4 + 9 + 16$. Ta có thể dùng bất kỳ chữ nào không có nghĩa khác trong tổng. Các chữ thường dùng là $i$, $j$, $k$ và $m$. Tương tự, tên của biến trong một [[function-machine|hàm số]] ở S17 không quan trọng: $f(x) = x^2$ và $f(t) = t^2$ cho cùng một hàm số.

Vậy chỉ số chỉ tồn tại bên trong tổng. Sau khi tổng được tính xong, chỉ số không còn nữa. Giá trị của $\sum_{k=1}^{n} k$ phụ thuộc vào $n$, nhưng không phụ thuộc vào $k$. Hỏi “giá trị của tổng khi $k = 3$” là vô nghĩa.

Các cận cũng có thể là chữ. Trong $\sum_{k=1}^{n} a_k$, cận trên là $n$, nên tổng này là [[sum-of-first-terms|tổng n số hạng đầu]] $S_n$ ở Chương 3:
$$ S_n = \sum_{k=1}^{n} a_k. $$
Kết quả của @prop:gau-first-n được viết là $\sum_{k=1}^{n} k = \frac{n(n + 1)}{2}$ trong ký hiệu mới.

::: pitfall pit:sig-letters (Chỉ số và cận là hai chữ khác nhau)
Lan viết $\sum_{k=1}^{n} n = 1 + 2 + \dots + n$. Điều này sai. Số hạng $n$ không chứa chỉ số $k$, nên cả $n$ số hạng đều bằng $n$, và tổng bằng $n \cdot n = n^2$. Tổng $1 + 2 + \dots + n$ là $\sum_{k=1}^{n} k$. Hãy nhìn vào số hạng: chữ thay đổi từ số hạng này sang số hạng khác phải là chỉ số.
:::

## Từ ba dấu chấm đến ký hiệu

Để viết một tổng bằng ký hiệu, hãy tìm một quy tắc cho mỗi số hạng theo vị trí của nó. Sau đó tìm vị trí đầu tiên và vị trí cuối cùng.

::: example ex:sig-write (Tìm quy tắc)
(a) $2 + 4 + 6 + \dots + 100$. Các số hạng là $2k$. Số hạng đầu ứng với $k = 1$ và số hạng cuối $100 = 2 \cdot 50$ ứng với $k = 50$. Vậy tổng là $\sum_{k=1}^{50} 2k$.

(b) $5 + 8 + 11 + \dots + 62$. Đây là một [[arithmetic-sequence|cấp số cộng]] với [[common-difference|công sai]] 3, nên các số hạng của nó là $3k + 2$. Số hạng đầu ứng với $k = 1$, và $3k + 2 = 62$ cho $k = 20$. Vậy tổng là $\sum_{k=1}^{20} (3k + 2)$.

(c) $\frac12 + \frac23 + \frac34 + \dots + \frac{9}{10}$. Các số hạng là $\frac{k}{k + 1}$ với $k = 1$ đến 9, nên tổng là $\sum_{k=1}^{9} \frac{k}{k + 1}$.

(d) $1 - 2 + 3 - 4 + \dots - 10$. Độ lớn của các số hạng là $k$, và các dấu thay đổi. Thừa số $(-1)^{k+1}$ bằng $+1$ khi $k$ lẻ và bằng $-1$ khi $k$ chẵn. Vậy tổng là $\sum_{k=1}^{10} (-1)^{k+1} k$, và giá trị của nó là $-5$.
:::

Có nhiều hơn một câu trả lời đúng. Phần (b) cũng bằng $\sum_{k=0}^{19} (3k + 5)$, với chỉ số từ 0 đến 19. @sec:sig-counting chỉ ra cách chuyển từ dạng này sang dạng kia.

Ký hiệu $\sum$ không cho ta một phương pháp cộng mới. Nó là một cách nói ngắn gọn và chính xác những số nào cần cộng. Ba dấu chấm bắt người đọc đoán quy tắc; ký hiệu thì nêu rõ quy tắc.

::: check chk:sig-symbol
1. Viết ra và tính $\sum_{k=2}^{6} (10 - k)$.
2. Viết $1 + 8 + 27 + \dots + 1000$ bằng ký hiệu $\sum$.
3. Viết $\frac13 + \frac19 + \frac{1}{27} + \dots + \frac{1}{729}$ bằng ký hiệu $\sum$.
4. $\sum_{k=1}^{5} k^3$ có bằng $\sum_{m=1}^{5} m^3$ không? Vì sao?
:::
