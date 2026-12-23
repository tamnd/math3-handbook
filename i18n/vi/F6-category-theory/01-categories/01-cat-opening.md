---
title: Một hình vẽ trong bốn cuốn sách
source: content/F6-category-theory/01-categories/01-cat-opening.md
source_hash: "e66c554d"
translator: agent
reviewed_by: ""
---

Mục này đọc lần lượt từng phần trong bốn phần của @fig:cat-opening, với các phần tử được đưa trở lại. Sau đó mục này lại bỏ các phần tử đi và hỏi còn lại gì. Câu trả lời là định nghĩa của mục sau.

## Nhóm tự do

Cho $S = \{a, b\}$ và cho $G = S_3$. Cho $a$ ứng với chuyển vị $(1\,2)$ và $b$ ứng với chu trình $(1\,2\,3)$. A3 đã chứng minh rằng ánh xạ $f \colon S \to G$ này mở rộng được thành đúng một đồng cấu $\varphi \colon F(S) \to G$ (A3, @thm:pres-universal). Cách mở rộng là bắt buộc. Một từ như $a b^{-1} a$ phải đi đến $(1\,2)(1\,2\,3)^{-1}(1\,2)$, vì $\varphi$ bảo toàn tích và nghịch đảo. Chứng minh trong A3 đã chỉ ra rằng giá trị bắt buộc này được xác định tốt trên các từ rút gọn và bảo toàn tích.

Phần (a) của hình vẽ phát biểu này bằng ba mũi tên. Mũi tên $S \to F(S)$ gửi mỗi chữ cái đến từ có độ dài một. Mũi tên $f \colon S \to G$ được cho trước. Mũi tên nét đứt $\varphi$ là đồng cấu tồn tại và duy nhất, và tam giác nói rằng $\varphi(s) = f(s)$ với mỗi $s \in S$. Có hai loại mũi tên xuất hiện: hàm giữa các tập và đồng cấu giữa các nhóm. Ta ghi nhận điều này, và sẽ quay lại nó ở Chương 6.

## Vành đa thức

Cho $R = \mathbb{Z}$, cho $S = \mathbb{Z}/7$, cho $\psi \colon \mathbb{Z} \to \mathbb{Z}/7$ là phép rút gọn modulo $7$, và cho $s = 3$. A4 đã chứng minh rằng có đúng một đồng cấu vành $\Phi \colon \mathbb{Z}[x] \to \mathbb{Z}/7$ trùng với $\psi$ trên các hằng số và biến $x$ thành $3$ (A4, @prop:pring-universal). Đó là phép lấy giá trị tại $3$, theo sau là phép rút gọn:
$$ \Phi(x^2 + 1) = 3^2 + 1 = 10 = 3 \text{ trong } \mathbb{Z}/7 . $$
Một lần nữa giá trị là bắt buộc. Một đồng cấu vành bảo toàn tổng và tích, nên giá trị của nó tại $a_0 + a_1 x + \dots + a_m x^m$ được xác định ngay khi biết các giá trị của nó tại các hằng số và tại $x$. Phần (b) vẽ phát biểu này thành một tam giác, với phép nhúng $\mathbb{Z} \to \mathbb{Z}[x]$, đồng cấu $\psi$ cho trước và $\Phi$ nét đứt.

## Tích các không gian

Cho $Z = [0, 2\pi]$ và $X = Y = \mathbb{R}$, và lấy các ánh xạ liên tục $\cos \colon Z \to X$ và $\sin \colon Z \to Y$. Ánh xạ cặp $t \mapsto (\cos t, \sin t)$ đi từ $Z$ đến $X \times Y$, và nó vạch ra đường tròn đơn vị. G1 đã chứng minh rằng một ánh xạ vào một tích liên tục khi và chỉ khi các tọa độ của nó liên tục (G1, @thm:spq-product-universal). Vậy ánh xạ cặp liên tục. Nó cũng là ánh xạ $h$ duy nhất có $p_1 \circ h = \cos$ và $p_2 \circ h = \sin$, vì một điểm của $X \times Y$ được xác định bởi hai tọa độ của nó. Phần (c) vẽ $h$ thành mũi tên nét đứt, cùng với hai phép chiếu $p_1$ và $p_2$ đi ra từ $X \times Y$.

## Cận trên nhỏ nhất

Sắp thứ tự các ước của $12$ theo quan hệ chia hết: $a \le c$ khi $a$ là ước của $c$. Cận trên nhỏ nhất của $4$ và $6$ là $12$, bội chung nhỏ nhất của chúng. F1 đã định nghĩa cận trên nhỏ nhất bằng hai điều kiện: nó là một cận trên, và nó nằm dưới mọi cận trên (F1, @def:least-upper-bound). Ta ký hiệu nó là $a \vee b$. Điều kiện thứ hai nói rằng nếu $a \le c$ và $b \le c$ thì $a \vee b \le c$. Phần (d) vẽ các quan hệ $a \le c$ và $b \le c$ thành mũi tên, và $a \vee b \le c$ thành mũi tên nét đứt. Ở đây giữa hai phần tử có nhiều nhất một mũi tên, nên tính duy nhất có sẵn, và chỉ sự tồn tại mới mang nội dung.

## Điểm chung của bốn hình vẽ

Mỗi phát biểu có cùng một dạng.

1. Một số vật được cho trước: một tập và một nhóm, hai vành, ba không gian, ba phần tử của một tập sắp thứ tự bộ phận.
2. Một số mũi tên giữa chúng được cho trước.
3. Khi đó có thêm một mũi tên tồn tại, và nó là mũi tên duy nhất làm cho các tam giác khớp nhau.

Để phát biểu dạng này một lần cho cả bốn trường hợp, ta cần một khung có các vật, các mũi tên giữa chúng, và một cách nối hai mũi tên đầu nối đuôi. Ta cũng cần quy tắc “tam giác khớp nhau”, nghĩa là hai cách đi vòng quanh hình vẽ cho cùng một mũi tên. Ngoài những thứ đó, không có gì khác tham gia vào bốn hình vẽ.

Các mũi tên có điểm gì chung? Một đồng cấu nhóm, một đồng cấu vành, một ánh xạ liên tục và một quan hệ $a \le c$ là những thứ khác nhau. Nhưng trong mỗi trường hợp:

1. hai mũi tên $X \to Y$ và $Y \to Z$ cho một mũi tên $X \to Z$;
2. phép hợp thành này có tính kết hợp;
3. mỗi vật có một mũi tên đến chính nó, mũi tên này không làm thay đổi gì khi bạn hợp thành với nó.

Với các ánh xạ, các sự kiện này là tính kết hợp của hàm hợp và ánh xạ đồng nhất. Với một tập sắp thứ tự bộ phận, chúng là tính bắc cầu và tính phản xạ. Mục sau lấy ba sự kiện này làm định nghĩa của một phạm trù. Trong ngôn ngữ phạm trù, bốn mũi tên nét đứt là bốn trường hợp của cùng một khái niệm, tính chất phổ dụng của Chương 4.

## Câu hỏi của cuốn sách

Bốn chứng minh trong các cuốn sách trước có các chi tiết khác nhau. Chứng minh cho nhóm tự do làm việc với các từ rút gọn, còn chứng minh cho vành đa thức làm việc với các hệ số. Cuốn sách này hỏi phần nào của một chứng minh như vậy phụ thuộc vào các phần tử, và phần nào chỉ phụ thuộc vào các mũi tên.

Một phần chỉ phụ thuộc vào các mũi tên có thể được chứng minh một lần và dùng trong mọi phạm trù. Đây là một ví dụ đầu tiên, mà Chương 4 chứng minh bằng bổ đề Yoneda. Lấy hai vật có cùng một tính chất phổ dụng, chẳng hạn hai nhóm cùng thỏa mãn phát biểu về nhóm tự do trên $S$. Khi đó có đúng một đẳng cấu giữa chúng tương thích với các mũi tên đã cho. Chỉ một chứng minh đó bao quát nhóm tự do, vành đa thức, tích các không gian và cận trên nhỏ nhất.

Cái giá phải trả là một thói quen mới. Một mũi tên không phải lúc nào cũng là một hàm, và một vật không nhất thiết có phần tử. Trong phạm trù của một tập sắp thứ tự bộ phận, một mũi tên là sự kiện $a \le c$. Trong phạm trù của một nhóm, chỉ có một vật, và một mũi tên là một phần tử của nhóm. Các ví dụ trong @sec:cat-small làm cho các trường hợp này trở nên cụ thể.

::: check chk:cat-opening
1. Trong phần (a), $\varphi(a b)$ là hoán vị nào của $\{1, 2, 3\}$?
2. Trong phần (b), $\Phi(x^3 + 2x)$ bằng bao nhiêu trong $\mathbb{Z}/7$?
3. Trong phần (d), với $a = 2$ và $b = 3$ trong các ước của $12$, $a \vee b$ bằng bao nhiêu, và những $c$ nào thỏa mãn $a \le c$ và $b \le c$?
:::
