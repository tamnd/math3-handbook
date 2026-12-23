---
title: "Đáp án bài kiểm tra"
source: content/F9-forcing/99-back/01-f9-answers.md
source_hash: "5a5c3d29"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:f9-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu ấy.

1. Mỗi phần tử của $x$ là một tập con của $x$, nên $x$ bắc cầu. Nó không phải là một số thứ tự, vì phần tử $\{\{\emptyset\}\}$ của nó không bắc cầu: tập này có phần tử $\{\emptyset\}$ mà không có phần tử $\emptyset$. Ba phần tử có hạng 0, 1 và 2, nên $x$ có hạng 3. (F3, Mục 2.4, 3.4 và 10.2.)
2. Mỗi tập con khác rỗng có một phần tử tối tiểu, là phần tử đầu tiên trong $a$, $b$, $c$ thuộc nó. Ba phần tử có các tập phần tử đứng trước là $\emptyset$, $\{a\}$ và $\{b\}$, và các tập này khác nhau. Phép co đưa $a$ tới $\emptyset$, $b$ tới $\{\emptyset\}$ và $c$ tới $\{\{\emptyset\}\}$, và ảnh của nó là tập $x$ của Câu 1. Khi có $a \mathrel{E} c$, điểm $c$ đi tới $\{\emptyset, \{\emptyset\}\} = 2$, và ảnh là số thứ tự 3. (F3, Mục 4.6.)
3. Tiên đề thay thế sai. Hàm $n \mapsto \omega + n$ được một công thức xác định trên phần tử $\omega$ của $V_{\omega + \omega}$, và mọi giá trị của nó đều nằm trong $V_{\omega + \omega}$. Tập các giá trị có hạng $\omega + \omega$, nên nó không phải là một phần tử. (F3, Mục 10.4.)
4. Có $\aleph_2$ tập con hữu hạn, vì $\aleph_2^n = \aleph_2$ với mỗi $n \ge 1$. Số tập con đếm được là $\aleph_2^{\aleph_0}$. Theo công thức Hausdorff, số này là $\aleph_2 \cdot \aleph_1^{\aleph_0}$, và khi có CH nó là $\aleph_2 \cdot 2^{\aleph_0} = \aleph_2$. (F3, Mục 6.4, 6.6 và 8.6.)
5. $2^{\aleph_0} \le \aleph_1^{\aleph_0} \le (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0}$, nên hai bản số đầu bằng nhau. Cả hai đều không lớn hơn $2^{\aleph_1}$. Khi có GCH, chúng là $\aleph_1$, và $2^{\aleph_1} = \aleph_2$ thì lớn hơn. (F3, Mục 6.5 và 8.6.)
6. Các độ đồng cuối là $\omega$, $\omega_1$ và $\aleph_{\omega + 1}$. Độ đồng cuối của $2^{\aleph_0}$ là không đếm được, nên chỉ $\aleph_\omega$ bị loại trừ. (F3, Mục 8.1, 8.2 và 8.4.)
7. Các số thứ tự giới hạn đếm được lập thành một tập club trong $\omega_1$, nên chúng là một tập dừng. Theo bổ đề Fodor, $f$ là hằng trên một tập dừng. Một tập con dừng của $\omega_1$ không bị chặn, nên nó không đếm được. (F3, Mục 9.4 đến 9.6.)
8. Một mô hình của ZFC trong đó $\varphi$ sai là đủ, theo tính đúng đắn. Nếu $\varphi$ không có chứng minh, thì ZFC cùng với $\neg\varphi$ là phi mâu thuẫn, và định lý đầy đủ cho một mô hình của nó. Nếu ZFC phi mâu thuẫn, nó không thể chứng minh rằng nó có một mô hình. Một chứng minh như vậy sẽ cho thấy tính phi mâu thuẫn của chính nó, trái với định lý bất toàn thứ hai. (F2, Mục 6.5, 7.5 và 11.6.)
9. Không. Công thức “có một điểm nằm giữa $x$ và $y$” đúng cho 0 và 2 trong $\mathbb{Z}$ và sai trong $2\mathbb{Z}$. Một đẳng cấu giữa hai thứ tự không giúp gì, vì nó dịch chuyển các điểm. Câu trả lời cho câu hỏi cuối là có, theo định lý Löwenheim-Skolem đi xuống với tập $\{\pi\}$. (F2, Mục 8.4 và 8.5.)
10. Hãy lấy lớp của dãy $n \mapsto n$. Nó lớn hơn lớp của hằng $m$, vì tập $\{n : n > m\}$ có phần bù hữu hạn và do đó thuộc $U$. Mọi tập con hữu hạn đều bị chặn, vì câu “với mọi $x$ và $y$ có một $z$ lớn hơn cả hai” đúng trong $(\omega, <)$ và do đó đúng trong siêu lũy thừa, theo định lý Łoś. (F2, Mục 8.3.)
11. Nếu $a \le b$, thì $a \wedge \neg b \le b \wedge \neg b = 0$. Nếu $a \wedge \neg b = 0$, thì $a = (a \wedge b) \vee (a \wedge \neg b) = a \wedge b$, nên $a \le b$. Đại số này có 5 nguyên tử, là các tập có một phần tử, và có 32 phần tử. (F2, Mục 2.3 và 2.4.)
12. $\mathbb{Q}$ là hợp đếm được của các tập có một điểm, và mỗi tập đó không đâu trù mật. Nếu các số vô tỉ lập thành một tập gầy, thì $\mathbb{R}$ sẽ là hợp của hai tập gầy và do đó là tập gầy. Định lý phạm trù Baire nói rằng điều này không đúng. (N3, Mục 9.1 và 9.2.)
13. Hãy liệt kê các số hữu tỉ thành $q_0, q_1, \ldots$ và lấy quanh $q_n$ một khoảng mở có độ dài $2^{-n-1}/1000$. Tổng độ dài là $1/1000$. Cách này cũng dùng được cho mỗi $\varepsilon > 0$, nên $\mathbb{Q}$ có độ đo không. (N3, Mục 13.1.)
14. Nếu $x(k) = 1$ với $k \ge n$, thì mọi điểm trùng với $x$ cho tới vị trí $k$ đều thuộc $D_n$, nên $D_n$ mở. Một tập mở cơ sở cố định hữu hạn giá trị, và ta có thể chọn giá trị 1 ở một vị trí sau đó, nên $D_n$ trù mật. Các điểm thuộc mọi $D_n$ là các điểm có vô hạn giá trị 1. Tập các điểm chỉ có hữu hạn giá trị 1 là đếm được, nên có $2^{\aleph_0}$ điểm thuộc mọi $D_n$. (G1, Mục 11.2 và 11.3.)
15. $\mathbb{Q}$ không phải là không gian Ba Lan. Nó là hợp đếm được của các tập đóng có một điểm, và mỗi tập đó có phần trong rỗng. Điều này trái với định lý phạm trù Baire. Khoảng $(0, 1)$ đồng phôi với $\mathbb{R}$ và nhận từ đó một metric đầy đủ. Trong $\omega^\omega$, hãy cho hai điểm khác nhau có khoảng cách $2^{-n}$ nếu $n$ là vị trí đầu tiên mà chúng khác nhau. Metric này đầy đủ, và các dãy bằng 0 từ một vị trí nào đó trở đi lập thành một tập trù mật đếm được. (G1, Mục 11.3.)
