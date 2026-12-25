---
title: "Độ phức tạp không tính được"
source: content/F5-computability/12-kolmogorov-complexity/03-kolm-uncomputable.md
source_hash: "ce70ebd6"
translator: agent
reviewed_by: ""
---

Nghịch lý Berry hỏi về “số nguyên nhỏ nhất không gọi tên được bằng ít hơn mười chín âm tiết”. Cụm từ đó (trong tiếng Anh) có mười tám âm tiết, nên nó gọi tên số nguyên ấy bằng ít hơn mười chín âm tiết. Russell công bố nghịch lý này năm 1908 và ghi công cho G. G. Berry ở Thư viện Bodleian tại Oxford [@russell1908]. “Gọi tên được” quá mơ hồ để chứng minh, nhưng “được in ra bởi một chương trình độ dài $\ell$” thì không, và nghịch lý trở thành một định lý.

::: theorem thm:kolm-uncomputable ($C$ không tính được) {lean="none: chứng minh cần một máy tìm các xâu có độ phức tạp cao, và chứng minh này dài"}
Cho $g$ là một hàm tính được toàn phần từ các xâu vào $\mathbb{N}$ với $g(x) \le C(x)$ với mọi $x$. Khi đó $g$ bị chặn. Nói riêng, $C$ không tính được.
:::

::: proof
Giả sử $g$ không bị chặn. Gọi $B$ là máy mà trên $p$ đặt $L = \mathrm{num}(p)$, duyệt các xâu $x$ theo thứ tự, và in ra $x$ đầu tiên có $g(x) > L$. Vì $g$ toàn phần và không bị chặn, $B$ toàn phần. Đặt $x_L = B(\mathrm{str}(L))$. Khi đó
$$ L < g(x_L) \le C(x_L) \le C_B(x_L) + c_B \le |\mathrm{str}(L)| + c_B \le \log_2(L + 1) + c_B $$
theo @thm:kolm-invariance. Điều này sai ngay khi $L \ge \log_2(L + 1) + c_B$, và bất đẳng thức đó đúng với mọi $L$ đủ lớn. Vậy $g$ bị chặn. Bản thân $C$ không bị chặn theo @thm:kolm-incompressible, nên nó không tính được.
:::

Máy $B$ chính là nghịch lý: nó in ra một xâu có độ phức tạp trên $L$, và chương trình của nó có khoảng $\log_2 L$ bit. @fig:kolm-berry vẽ hai vế của bất đẳng thức.

::: figure fig:kolm-berry {fig=f5-kolm-berry width=0.9}
Bên trái: chương trình tìm xâu $x$ đầu tiên có $g(x) > L$, gồm mã của $B$ và số $L$ viết ở hệ nhị phân. Bên phải: đường thẳng $L$ và đường cong $\log_2(L + 1) + c_B$ với một giá trị của $c_B$. Vượt qua giao điểm $L_B$ của chúng, xâu tìm được sẽ có $C(x) > L$ và một mô tả ngắn hơn $L$.
:::

Vậy không chương trình nào tính được một cận dưới của $C$ mà tăng lên vô hạn. Cận trên thì khác. Hãy chạy $U$ trên mọi chương trình ngắn cùng lúc; mỗi khi một chương trình dừng với đầu ra $x$, độ dài của nó là một cận trên của $C(x)$.

::: proposition prop:kolm-from-above ($C$ tính được từ trên) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $c$ là hằng số của @prop:kolm-upper, và cho $C_s(x)$ là $|p|$ nhỏ nhất trong các $p$ với $|p| \le |x| + c$ mà trên đó $U$ dừng với đầu ra $x$ trong vòng $s$ bước, hoặc là $|x| + c$ nếu không có chương trình nào như vậy. Khi đó $C_s(x)$ tính được theo $s$ và $x$, nó không tăng theo $s$, và $C(x) = \lim_{s \to \infty} C_s(x)$. Do đó:

1. $C$ tính được theo giới hạn như một hàm của $\mathrm{num}(x)$ (@def:ahier-limit-computable);
2. tập $\{ (x, L) : C(x) \le L \}$ là c.e., như một tập các cặp $(\mathrm{num}(x), L)$ qua hàm ghép cặp (@alg:rgm-pair), và tập các xâu $x$ có $C(x) < |x|$ cũng vậy.
:::

::: proof
Có hữu hạn $p$ với $|p| \le |x| + c$, và một lần chạy $U$ trong $s$ bước là một phép tính. Nhiều bước hơn cho nhiều chương trình dừng hơn, nên $C_s(x)$ không tăng. Một mô tả ngắn nhất của $x$ có độ dài nhiều nhất là $|x| + c$, và lần chạy của nó dừng trong vòng một số bước $s_0$ nào đó, nên $C_s(x) = C(x)$ với $s \ge s_0$. Với ý 2, $C(x) \le L$ khi và chỉ khi $C_s(x) \le L$ với một $s$ nào đó, và đây là dạng 4 của @thm:cenum-equivalent-forms. Các xâu $x \ne \varepsilon$ có $C(x) < |x|$ là các xâu có $(x, |x| - 1)$ nằm trong tập này, và $\varepsilon$ không phải là một trong số chúng.
:::

Mỗi dự đoán $C_s(x)$ chỉ có thể đi xuống, nhưng không chương trình nào biết khi nào nó đã đạt tới giới hạn. Theo @exr:kolm-immune, các xâu $x$ có $C(x) < |x|$ tạo thành một tập đơn tự nhiên (@def:tdeg-simple).

::: check chk:kolm-uncomputable
1. Trong chứng minh của @thm:kolm-uncomputable, giả thiết $g$ toàn phần được dùng ở đâu?
2. Hàm $x \mapsto \min(C(x), 5)$ có tính được không? Câu trả lời của bạn có mâu thuẫn với @thm:kolm-uncomputable không?
3. Tập $\{ x : C(x) \ge |x| \}$ có quyết định được không? Nó có là c.e. không?
:::
