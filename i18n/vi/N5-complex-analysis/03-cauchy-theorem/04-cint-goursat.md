---
title: Định lý Goursat
source: content/N5-complex-analysis/03-cauchy-theorem/04-cint-goursat.md
source_hash: "2222189d"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình trên một đĩa đáng lẽ phải có một nguyên hàm, và theo @cor:cint-primitive-star chỉ cần chứng tỏ rằng các tích phân của nó dọc biên của các tam giác triệt tiêu. Định lý Green cho ngay điều này khi $f'$ liên tục, như @sec:cint-disc chỉ ra. Goursat tìm ra một chứng minh chỉ dùng sự tồn tại của đạo hàm phức tại mỗi điểm.

## Tam giác và biên của chúng

Cho $T$ là một tam giác với các đỉnh $z_0, z_1, z_2$, và cho $\partial T = [z_0, z_1, z_2, z_0]$. Cho $m_0, m_1, m_2$ là trung điểm của các cạnh $[z_1, z_2]$, $[z_2, z_0]$ và $[z_0, z_1]$. Các đoạn thẳng nối các trung điểm cắt $T$ thành bốn tam giác
$$ T^{(1)} = [z_0, m_2, m_1] , \quad T^{(2)} = [m_2, z_1, m_0] , \quad T^{(3)} = [m_1, m_0, z_2] , \quad T^{(4)} = [m_0, m_1, m_2] , $$
trong đó danh sách các đỉnh cho hướng của biên. Mỗi đoạn thẳng bên trong xuất hiện trong hai trong bốn biên, mỗi lần theo một chiều. Theo @prop:cint-reparametrization hai tích phân triệt tiêu nhau, và do đó
$$ \oint_{\partial T} f(z) \, dz = \sum_{j=1}^{4} \oint_{\partial T^{(j)}} f(z) \, dz $$ {#eq:cint-four-triangles}
với mỗi hàm $f$ liên tục trên $T$. Mỗi tam giác nhỏ đồng dạng với $T$ theo tỉ số $\frac12$. Vậy nó có đường kính bằng nửa đường kính $d$ và chu vi bằng nửa chu vi $\ell$ của $T$.

Nếu ba đỉnh nằm trên một đường thẳng, tam giác là một đoạn thẳng, và biên của nó đi dọc đoạn thẳng rồi quay lại. Khi đó mọi tích phân dọc $\partial T$ triệt tiêu theo phần 3 và 4 của @prop:cint-reparametrization. Vậy chỉ các tam giác có phần trong mới cần chứng minh.

## Định lý

Kết quả tiếp theo là **định lý Goursat**. Phần thứ hai của nó cho phép một điểm mà tại đó $f$ chỉ liên tục.

::: theorem thm:cint-goursat (Định lý Goursat) {lean="none: Mathlib có tích phân trên biên của một hình chữ nhật, nhưng không có tích phân trên biên của một tam giác"}
Cho $U$ là một tập mở, và cho $T \subseteq U$ là một tam giác.

1. Nếu $f$ chỉnh hình trên $U$, thì $\oint_{\partial T} f(z) \, dz = 0$.
2. Điều đó vẫn đúng nếu $f$ liên tục trên $U$ và chỉnh hình trên $U \setminus \{p\}$ với một điểm $p \in U$.
:::

::: proof
Phần 1. Đặt $\eta = \big| \oint_{\partial T} f \big|$. Theo @eq:cint-four-triangles một trong bốn tam giác, gọi là $T_1$, có $\big| \oint_{\partial T_1} f \big| \ge \eta / 4$. Lặp lại với $T_1$ thay cho $T$, và cứ thế. Điều này cho các tam giác lồng nhau $T \supseteq T_1 \supseteq T_2 \supseteq \cdots$ với
$$ \Big| \oint_{\partial T_n} f(z) \, dz \Big| \ge \frac{\eta}{4^n} , \qquad \operatorname{diam} T_n = \frac{d}{2^n} , \qquad L(\partial T_n) = \frac{\ell}{2^n} . $$
Các tập $T_n$ đóng, khác rỗng và lồng nhau, và đường kính của chúng dần tới $0$. Vì $\mathbb{C}$ đầy đủ, theo @thm:cmpl-cantor-intersection chúng có đúng một điểm chung $z_0$, và $z_0 \in T \subseteq U$.

Hàm $f$ có đạo hàm phức tại $z_0$. Vậy
$$ f(z) = f(z_0) + f'(z_0)(z - z_0) + \varepsilon(z)(z - z_0) , $$
trong đó $\varepsilon(z) \to 0$ khi $z \to z_0$. Hàm tuyến tính $f(z_0) + f'(z_0)(z - z_0)$ có một nguyên hàm, là một đa thức bậc $2$. Tích phân của nó dọc đường cong đóng $\partial T_n$ bằng $0$ theo @thm:cint-primitive-integral. Với $z \in \partial T_n$ ta có $|z - z_0| \le \operatorname{diam} T_n$, vì $z_0 \in T_n$. Đặt $\varepsilon_n = \sup_{z \in T_n} |\varepsilon(z)|$. Ước lượng theo độ dài cho
$$ \frac{\eta}{4^n} \le \Big| \oint_{\partial T_n} \varepsilon(z)(z - z_0) \, dz \Big| \le \varepsilon_n \, \frac{d}{2^n} \, \frac{\ell}{2^n} . $$
Vậy $\eta \le d \, \ell \, \varepsilon_n$ với mỗi $n$. Các tam giác $T_n$ co lại về $z_0$, nên $\varepsilon_n \to 0$, và $\eta = 0$.

Phần 2. Nếu $p \notin T$, phần 1 áp dụng cho $f$ trên tập mở $U \setminus \{p\}$. Giả sử $p$ là một đỉnh, chẳng hạn $p = z_0$. Với $0 < s < 1$ đặt $q = z_0 + s(z_1 - z_0)$ và $r = z_0 + s(z_2 - z_0)$. Tam giác $T$ là hợp của các tam giác $[z_0, q, r]$, $[q, z_1, z_2]$ và $[q, z_2, r]$, và các cạnh bên trong triệt tiêu nhau như trước. Hai tam giác sau không chứa $p$, nên tích phân của chúng bằng $0$. Tam giác thứ nhất có chu vi $s \ell$. Cho $M$ là giá trị lớn nhất của $|f|$ trên $T$. Khi đó
$$ \Big| \oint_{\partial T} f(z) \, dz \Big| = \Big| \oint_{[z_0, q, r, z_0]} f(z) \, dz \Big| \le M s \ell , $$
với mọi $s > 0$, và do đó tích phân bằng $0$. Nếu $p$ nằm trong $T$ nhưng không phải là đỉnh, các đoạn thẳng từ $p$ tới ba đỉnh cắt $T$ thành ba tam giác có đỉnh $p$. Một số trong chúng có thể là đoạn thẳng. Các biên của chúng cộng lại thành $\partial T$, và mỗi biên có tích phân bằng $0$.
:::

@fig:cint-goursat vẽ các tam giác lồng nhau. Chỉ $f'(z_0)$ tại một điểm $z_0$ tham gia vào ước lượng, nhưng $z_0$ không được biết trước.

::: figure fig:cint-goursat {fig=n5-cint-goursat width=0.55}
Bốn bước của phép chia nhỏ trong chứng minh của @thm:cint-goursat, với tam giác có các đỉnh $0$, $4$ và $1 + 3i$. Ở mỗi bước tam giác được cắt thành bốn bởi các đoạn thẳng nối trung điểm các cạnh của nó, và một trong bốn tam giác được giữ lại. Các tam giác được giữ lại $T_1, \dots, T_4$ được tô ngày càng đậm. Chu vi của $T_4$ bằng $\frac{1}{16}$ chu vi $4 + \sqrt{10} + \sqrt{18} \approx 11.405$ của $T$.
:::

## Hình chữ nhật và các hình khác

Cùng chứng minh đó dùng được cho hình chữ nhật. Một hình chữ nhật với các cạnh song song với các trục được cắt thành bốn hình chữ nhật bởi các đường thẳng qua tâm của nó, và các tích phân trên biên cộng lại như trong @eq:cint-four-triangles. @exr:cint-goursat-rectangle yêu cầu các chi tiết. Dạng này là dạng trong bài báo của Goursat và trong Mathlib.

Định lý không đúng với các hàm không có đạo hàm phức. Với $f(z) = \bar z$ và tam giác $T$ với các đỉnh $0$, $1$ và $i$, một phép tính dọc ba cạnh cho $\oint_{\partial T} \bar z \, dz = i$, bằng $2i$ lần diện tích của $T$. @exr:cint-conjugate-area giải thích thừa số $2i$ bằng định lý Green.

::: check chk:cint-goursat
1. Trong chứng minh của phần 1, vì sao $|z - z_0| \le \operatorname{diam} T_n$ với $z \in \partial T_n$?
2. Tính $\oint_{\partial T} z^2 \, dz$ với tam giác có các đỉnh $0$, $1$ và $i$, một lần bằng định lý Goursat và một lần bằng một nguyên hàm.
3. Chứng minh của phần 1 dùng $T \subseteq U$, chứ không chỉ $\partial T \subseteq U$, ở đâu?
:::
