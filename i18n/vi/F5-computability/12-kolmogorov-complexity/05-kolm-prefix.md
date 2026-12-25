---
title: "Độ phức tạp không tiền tố"
source: content/F5-computability/12-kolmogorov-complexity/05-kolm-prefix.md
source_hash: "b26b6e14"
translator: agent
reviewed_by: ""
---

Một chương trình $p$ của $U$ và mở rộng $p0$ của nó có thể cùng dừng, nên các chương trình của $U$ không thể được đọc như kết quả của các lần tung đồng xu. Các máy không tiền tố sửa chữa điều này.

## Máy không tiền tố và bất đẳng thức Kraft

Một tập $S$ các xâu là *không tiền tố* nếu không phần tử nào của $S$ là tiền tố thực sự của một phần tử khác. Các mã $\hat{s}$ của @sec:kolm-descriptions tạo thành một tập không tiền tố.

::: definition def:kolm-prefix-free (Máy không tiền tố)
Một **máy không tiền tố** là một máy có miền xác định không tiền tố. Với một máy như vậy $M$, đặt $K_M(x) = \min \{ |p| : M(p) = x \}$.
:::

::: lean def:kolm-prefix-free
:::

Một tập không tiền tố khác $\{ \varepsilon \}$ là một mã tiền tố theo nghĩa của D12, và bất đẳng thức Kraft ở đó (@prop:grd-kraft) chặn các phần hữu hạn của nó. Bất đẳng thức này chuyển sang được cho các tập vô hạn.

::: proposition prop:kolm-kraft (Bất đẳng thức Kraft) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Nếu $S$ là một tập không tiền tố các xâu thì $\sum_{p \in S} 2^{-|p|} \le 1$.
:::

::: proof
Cho $F \subseteq S$ hữu hạn và $\ell = \max_{p \in F} |p|$. Mỗi $p \in F$ là tiền tố của đúng $2^{\ell - |p|}$ xâu độ dài $\ell$, và các tập này rời nhau với các $p$ khác nhau, vì $F$ không tiền tố. Có $2^\ell$ xâu độ dài $\ell$, nên $\sum_{p \in F} 2^{\ell - |p|} \le 2^\ell$. Tổng trên $S$ là cận trên nhỏ nhất của các tổng trên các tập con hữu hạn của nó.
:::

@fig:kolm-kraft vẽ các mã $\hat{e}$ với $e = 0, \dots, 6$ như các lá của cây nhị phân. Một lá ở độ sâu $\ell$ sở hữu khoảng có độ đo $2^{-\ell}$ bên dưới nó, và các lá của một tập không tiền tố sở hữu các khoảng rời nhau. Tất cả các mã $\hat{e}$ gộp lại có độ đo $\sum_{k \ge 0} 2^k \cdot 2^{-(2k + 1)} = 1$.

::: figure fig:kolm-kraft {fig=f5-kolm-kraft width=0.9}
Các mã $\hat{e}$ của $e = 0, \dots, 6$ như các lá của cây nhị phân: $0$, $100$, $101$, $11000$, $11001$, $11010$, $11011$. Dưới mỗi lá là khoảng của nó trong $[0, 1)$, có độ đo $2^{-|\hat{e}|}$. Bảy độ đo này cộng lại bằng $7/8$, và các mã của $e \ge 7$ lấp đầy khoảng của $111$.
:::

## Độ phức tạp không tiền tố

Một máy không tiền tố phổ dụng cần thêm một bước, vì một chương trình $e$ có thể có miền xác định không phải là không tiền tố. Với mỗi $e$, gọi $M'_e$ là máy mà trên $p$ chạy $M_e$ trên mọi xâu cùng lúc bằng cách đan xen (@alg:halt-dovetail) cho tới khi thấy $p$ dừng. Nếu không xâu nào được thấy dừng trước $p$ là tiền tố của $p$ hoặc nhận $p$ làm tiền tố, thì $M'_e$ in ra $M_e(p)$; nếu không, nó chạy mãi. Miền xác định của $M'_e$ là không tiền tố, và $M'_e = M_e$ khi $M_e$ không tiền tố. Đặt $V(\hat{e} \, p) = M'_e(p)$. Khi đó $V$ là một máy không tiền tố, vì $\hat{e} \, p$ chỉ có thể là tiền tố của $\hat{e'} \, p'$ khi $e = e'$ và $p$ là tiền tố của $p'$.

Với mỗi $x$, **độ phức tạp không tiền tố** của nó là $K(x) = K_V(x)$. Chữ $K$ cũng là tên của tập dừng, nhưng đối số $x$ giúp phân biệt hai thứ này. Chứng minh của @thm:kolm-invariance cho $K(x) \le K_M(x) + |\hat{e}|$ với mọi máy không tiền tố $M = M_e$. Vì $V$ là một máy, $C(x) \le K(x) + c$. Theo bất đẳng thức Kraft, $\sum_x 2^{-K(x)} \le 1$, trong khi $\sum_x 2^{-C(x)}$ phân kỳ, vì $C(\mathrm{str}(n)) \le \log_2(n + 1) + c$ theo @prop:kolm-upper.

## Xác suất dừng

::: definition def:kolm-omega (Xác suất dừng)
Với một máy không tiền tố $M$, đặt $\Omega_M = \sum_{p \in \mathrm{dom}\, M} 2^{-|p|}$. Ta gọi **số $\Omega$ của Chaitin** là $\Omega = \Omega_V$.
:::

::: lean def:kolm-omega
:::

Hãy cho $M$ một chương trình từng bit một, lấy từ các lần tung một đồng xu cân đối, và để nó chỉ xin một bit mới khi cần. Vì miền xác định là không tiền tố, các lần chạy dừng là những biến cố rời nhau, và $\Omega_M$ là xác suất để $M$ dừng. Vậy $\Omega_M$ là *xác suất dừng* của $M$, và $0 \le \Omega_M \le 1$ theo @prop:kolm-kraft.

Gọi $\Omega_{M, s}$ là tổng của $2^{-|p|}$ trên các $p$ với $|p| < s$ mà trên đó $M$ dừng trong vòng $s$ bước. Các số hữu tỉ này tính được từ $s$, chúng không giảm, và giới hạn của chúng là $\Omega_M$. Vậy $\Omega_M$ được xấp xỉ từ dưới, giống như $C$ được xấp xỉ từ trên trong @prop:kolm-from-above. Với $H$, thuật toán dưới đây sắp xếp các giai đoạn theo một cách khác, với cùng các tính chất. Một số thực $\alpha$ là *tính được* nếu có một chương trình tính từ $n$ một số hữu tỉ $q_n$ với $|\alpha - q_n| \le 2^{-n}$. Với $\Omega$, các xấp xỉ từ dưới không bao giờ đi kèm một cận như vậy.

::: theorem thm:kolm-omega-halting ($\Omega$ quyết định bài toán dừng) {lean="none: phát biểu dùng một máy không tiền tố phổ dụng, mà thư viện này chưa phát biểu"}
Cho $M$ là một máy không tiền tố có miền xác định không quyết định được.

1. Nếu một số hữu tỉ $r$ thỏa mãn $\Omega_M - 2^{-n} \le r < \Omega_M$, thì một chương trình biết $r$ quyết định được, với mọi $p$ có $|p| \le n$, liệu $M$ có dừng trên $p$ hay không.
2. $\Omega_M$ không tính được. Nói riêng, nó là số vô tỉ.
3. Từ $n$ bit đầu tiên của khai triển nhị phân của $\Omega_M$, một chương trình quyết định được, với mọi $p$ có $|p| \le n$, liệu $M$ có dừng trên $p$ hay không.
:::

::: proof
1. Tính $\Omega_{M, s}$ với $s = 0, 1, \dots$ cho tới khi $\Omega_{M, s} > r$, điều này xảy ra vì giới hạn lớn hơn $r$. Cho $|p| \le n$. Khi đó $M$ dừng trên $p$ khi và chỉ khi $p$ được tính trong $\Omega_{M, s}$. Nếu $M$ dừng trên một $p$ không được tính thì $\Omega_M \ge \Omega_{M, s} + 2^{-|p|} > r + 2^{-n} \ge \Omega_M$.
2. Giả sử có các $q_n$ như trong định nghĩa số thực tính được. Khi đó $r = q_{n + 2} - 2^{-n - 1}$ nằm giữa $\Omega_M - 2^{-n}$ và $\Omega_M - 2^{-n - 2}$, và ý 1 với $n = |p|$ quyết định được liệu $M$ có dừng trên $p$ hay không. Như vậy miền xác định của $M$ sẽ quyết định được. Mọi số hữu tỉ đều tính được, nên $\Omega_M$ là số vô tỉ.
3. Gọi $a$ là phân số nhị phân $0.\omega_1 \dots \omega_n$ của $n$ bit đầu tiên. Khi đó $a \le \Omega_M \le a + 2^{-n}$, và cả hai bất đẳng thức đều ngặt, vì $\Omega_M$ là số vô tỉ. Áp dụng ý 1 với $r = a$.
:::

Theo định lý s-m-n (@thm:halt-smn), có một hàm tính được toàn phần $g$ sao cho $M_{g(e)}$ chạy $\varphi_e(e)$ trên xâu rỗng và không có đầu ra trên các xâu khác. Khi đó $M'_{g(e)} = M_{g(e)}$, nên $V$ dừng trên $\widehat{g(e)}$ khi và chỉ khi $e \in K$ (@def:halt-halting-set). Vậy miền xác định của $V$ không quyết định được (@thm:halt-halting), và @thm:kolm-omega-halting áp dụng được cho $\Omega$. Chaitin đã chứng minh rằng $K(\omega_1 \dots \omega_n) \ge n - c$ với một hằng số $c$ và mọi $n$ [@chaitin1975]. Martin-Löf định nghĩa các dãy ngẫu nhiên bằng các phép kiểm định hiệu quả [@martinlof1966], và Schnorr và Levin chứng minh rằng đó chính là các dãy có tính chất này [@li2019]. Ta phát biểu các kết quả này mà không chứng minh. Levin đã tìm ra độ phức tạp không tiền tố một cách độc lập [@levin1974].

## Nhìn $\Omega$ lớn dần

Bản thân $\Omega$ nằm ngoài tầm với, nhưng một máy không tiền tố nhỏ cho thấy các xấp xỉ. Gọi $H$ là máy với $H(\hat{e}) = \mathrm{str}(\varphi_e(0))$, và không dừng trên chương trình nào khác. Miền xác định của nó là tập không tiền tố gồm các mã $\hat{e}$ có $\varphi_e(0) \downarrow$, và tập này không quyết định được theo @thm:rice-rice. Mỗi mã $\hat{e}$ có trọng số $2^{-(2 |\mathrm{str}(e)| + 1)}$. Trong Go, `RunH` là $H$ và `OmegaStages` tính các tổng dưới đây.

::: algorithm alg:kolm-omega (Các xấp xỉ dưới của $\Omega_H$)
Đầu vào: giai đoạn cuối $S$.

1. Với mỗi $e < S$, chạy $P_e$ trên đầu vào $0$ trong $S$ bước. Nếu nó dừng sau $t$ bước, $\hat{e}$ được thêm vào ở giai đoạn $\max(e + 1, t)$.
2. Với $s = 0, \dots, S$, đặt $\Omega_{H, s}$ là tổng chính xác của $2^{-(2 |\mathrm{str}(e)| + 1)}$ trên các $e$ đã được thêm vào tới giai đoạn $s$.
:::

Chương trình rỗng $P_0$ dừng ngay lập tức, nên $\Omega_{H, 1} = 1/2$. Sau đó $\Omega_{H, 4} = 25/32$, $\Omega_{H, 64} = 8017/8192$ và $\Omega_{H, 1024} = 2078365/2097152 \approx 0.991042$. Ở giai đoạn $1024$, có $153$ chương trình $e < 1024$ chưa dừng trong vòng $1024$ bước. @fig:kolm-omega cho thấy các giai đoạn. Mỗi $\Omega_{H, s}$ là một cận dưới, nhưng không giai đoạn nào cho biết tổng còn phải tăng thêm bao nhiêu.

::: figure fig:kolm-omega {fig=f5-kolm-omega width=1.0}
Các xấp xỉ dưới $\Omega_{H, s}$ từ `OmegaStages`, với $s = 1, \dots, 1024$ trên thang lôgarit. Chúng tăng theo các bước nhảy $2^{-(2 |\mathrm{str}(e)| + 1)}$ khi các chương trình $P_e$ dừng, và $\Omega_{H, 1024} \approx 0.991042$.
:::

::: check chk:kolm-prefix
1. Tập $\{ 0, 10, 110, 111 \}$ có không tiền tố không? Hãy tính tổng của nó trong bất đẳng thức Kraft.
2. Vì sao miền xác định của $U$ không phải là không tiền tố?
3. Trong ý 3 của @thm:kolm-omega-halting, tính vô tỉ của $\Omega_M$ được dùng ở đâu?
:::
