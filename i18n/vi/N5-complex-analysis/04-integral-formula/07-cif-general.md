---
title: Công thức tổng quát
source: content/N5-complex-analysis/04-integral-formula/07-cif-general.md
source_hash: "691ada34"
translator: agent
reviewed_by: ""
---

Chương 3 đã phát biểu định lý Cauchy cho chu trình (@thm:cint-general) và để lại chứng minh cho chương này. Chứng minh dưới đây là của Dixon [@dixon1971]. Nó chỉ dùng công thức trên một đĩa, định lý Morera và định lý Liouville, và nó đồng thời chứng minh công thức tích phân cho chu trình.

## Phát biểu

Nhắc lại từ @eq:cint-cycle rằng một chu trình $\Gamma$ là một tổng hình thức của các đường cong đóng trơn từng khúc, với tích phân và chỉ số được cộng trên các đường cong của nó. Điều kiện của định lý là $\Gamma$ không quấn quanh điểm nào nằm ngoài $U$. @fig:cif-cycle vẽ một chu trình trong một miền có hai lỗ.

::: figure fig:cif-cycle {fig=n5-cif-cycle width=0.55}
Miền $U$ là đĩa $|z| < 2.5$ (nét đứt) bỏ đi hai đĩa đóng bán kính $0.3$, được vẽ màu xám. Chu trình $\Gamma = C(0, 2) - C(-1, 0.6) - C(1, 0.6)$ chạy ngược chiều kim đồng hồ dọc theo đường tròn lớn và cùng chiều kim đồng hồ dọc theo hai đường tròn nhỏ. Chỉ số của nó bằng $1$ trên tập được tô và bằng $0$ bên trong các đường tròn nhỏ và bên ngoài đường tròn lớn, nên nó bằng $0$ tại mỗi điểm ngoài $U$.
:::

::: theorem thm:cif-general-formula (Định lý Cauchy và công thức Cauchy cho chu trình) {lean="none: Mathlib has no cycles and no winding numbers in the plane, and no homology form of the formula of Cauchy"}
Cho $U$ mở, và cho $\Gamma$ là một chu trình trong $U$ với $n(\Gamma, a) = 0$ với mỗi $a \notin U$. Khi đó với mỗi $f$ chỉnh hình trên $U$,
$$ n(\Gamma, z) f(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta \quad (z \in U \setminus \Gamma^*), \qquad \oint_\Gamma f(\zeta) \, d\zeta = 0 . $$ {#eq:cif-general}
:::

Lấy chu trình của @fig:cif-cycle và một điểm $z$ trong tập được tô. Công thức nói rằng $f(z)$ là tích phân trên đường tròn lớn trừ đi các tích phân trên hai đường tròn nhỏ, mỗi tích phân với trọng số $1/(\zeta - z)$. Với đường tròn $C(a, r)$ trong một đĩa, đó lại là @thm:cif-integral-formula.

## Chứng minh của Dixon

Chứng minh cần một hàm hai biến. Cho $f$ chỉnh hình trên $U$, và định nghĩa $g$ trên $U \times U$ bởi
$$ g(\zeta, z) = \frac{f(\zeta) - f(z)}{\zeta - z} \quad (\zeta \neq z), \qquad g(z, z) = f'(z) . $$

::: lemma lem:cif-difference-quotient (Thương sai phân là liên tục) {lean="none: thư viện này chỉ có việc tỉ sai phân chỉnh hình theo một biến, chưa có tính liên tục theo cả hai biến"}
Hàm $g$ liên tục trên $U \times U$. Với mỗi $\zeta \in U$ cố định, hàm $z \mapsto g(\zeta, z)$ chỉnh hình trên $U$.
:::

::: proof
Ngoài đường chéo $\zeta = z$, hàm $g$ là thương của các hàm liên tục. Cho $z_0 \in U$ và $D(z_0, \delta) \subseteq U$. Với $\zeta, z$ trong đĩa này, đoạn thẳng $[z, \zeta]$ nằm trong đĩa, và $f$ là một nguyên hàm của $f'$ ở đó. Vậy với $\zeta \neq z$,
$$ g(\zeta, z) = \frac{1}{\zeta - z} \int_{[z, \zeta]} f'(w) \, dw = \int_0^1 f'\big(z + t(\zeta - z)\big) \, dt , $$
và vế phải cũng bằng $f'(z)$ khi $\zeta = z$. Hàm $f'$ liên tục theo @cor:cif-smooth, và nó liên tục đều trên một đĩa đóng nhỏ hơn tâm $z_0$. Vậy tích phân dần tới $f'(z_0)$ khi $(\zeta, z) \to (z_0, z_0)$. Với $\zeta$ cố định, hàm $z \mapsto g(\zeta, z)$ chỉnh hình trên $U \setminus \{\zeta\}$ và liên tục tại $\zeta$, nên nó chỉnh hình trên $U$ theo định lý Goursat với một điểm ngoại lệ (@thm:cint-goursat) và @thm:cif-morera.
:::

::: proof
(Chứng minh @thm:cif-general-formula.) Với $z \in U$, định nghĩa
$$ h(z) = \frac{1}{2\pi i} \oint_\Gamma g(\zeta, z) \, d\zeta . $$
Với $z \in U \setminus \Gamma^*$, định nghĩa của chỉ số cho
$$ h(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta - n(\Gamma, z) f(z) , $$ {#eq:cif-dixon-h}
nên công thức @eq:cif-general nói rằng $h = 0$ trên $U \setminus \Gamma^*$. Ta chứng tỏ rằng $h$ là thu hẹp của một hàm nguyên bị chặn dần tới $0$ ở vô cùng.

Bước 1: $h$ chỉnh hình trên $U$. Chia mỗi đường cong của $\Gamma$ thành các mảnh trơn $\gamma \colon [\alpha, \beta] \to U$. Trên mỗi mảnh, hàm dưới dấu tích phân $g(\gamma(t), z) \gamma'(t)$ liên tục theo $(t, z)$ và chỉnh hình theo $z$, theo @lem:cif-difference-quotient. Vậy @prop:cif-integral-holomorphic áp dụng được cho mỗi mảnh, và $h$ chỉnh hình trên $U$.

Bước 2: một mở rộng. Cho $V = \{ z \in \mathbb{C} \setminus \Gamma^* : n(\Gamma, z) = 0 \}$. Tập này mở, vì chỉ số là hằng trên các thành phần của tập mở $\mathbb{C} \setminus \Gamma^*$ (@thm:cint-index-integer). Theo giả thiết, $V$ chứa mọi điểm nằm ngoài $U$, nên $U \cup V = \mathbb{C}$. Trên $V$ định nghĩa
$$ h_1(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$
Hàm này chỉnh hình trên $V$, lại theo @prop:cif-integral-holomorphic. Trên $U \cap V$ chỉ số bằng $0$, nên $h = h_1$ ở đó theo @eq:cif-dixon-h. Vậy hàm $\varphi$ bằng $h$ trên $U$ và bằng $h_1$ trên $V$ được định nghĩa tốt và là hàm nguyên.

Bước 3: $\varphi$ bằng $0$. Tập $V$ chứa thành phần không bị chặn của $\mathbb{C} \setminus \Gamma^*$, nên nó chứa mọi $z$ với $|z| > \rho$, với một $\rho$ nào đó. Với các $z$ như vậy, ước lượng theo độ dài cho
$$ |\varphi(z)| = |h_1(z)| \le \frac{L(\Gamma) \max_{\Gamma^*} |f|}{2\pi \, \operatorname{dist}(z, \Gamma^*)} \to 0 \quad (|z| \to \infty) , $$
trong đó $L(\Gamma)$ là tổng độ dài các đường cong của $\Gamma$. Vậy $\varphi$ bị chặn bên ngoài một đĩa lớn, và bị chặn trên đĩa đóng đó theo tính liên tục. Theo @thm:cif-liouville, $\varphi$ là hằng, và giới hạn của nó ở vô cùng bằng $0$. Vậy $h = 0$ trên $U$, và công thức đúng.

Với định lý, cố định $z \in U \setminus \Gamma^*$; một điểm như vậy tồn tại, vì $U$ mở và vết $\Gamma^*$ không chứa đĩa nào. Áp dụng công thức cho $F(\zeta) = (\zeta - z) f(\zeta)$, hàm này triệt tiêu tại $z$:
$$ 0 = n(\Gamma, z) F(z) = \frac{1}{2\pi i} \oint_\Gamma \frac{F(\zeta)}{\zeta - z} \, d\zeta = \frac{1}{2\pi i} \oint_\Gamma f(\zeta) \, d\zeta . $$
:::

Chứng minh chỉ dùng chỉ số qua hai sự kiện: nó là một số nguyên không đổi trên các thành phần, và nó bằng $0$ trên thành phần không bị chặn. Chứng minh không cần đồng luân, và không cần tôpô nào của miền ngoài điều kiện về chỉ số.

## Hai trường hợp đặc biệt

Nếu mọi đường cong đóng $\gamma$ trong $U$ đều đồng luân không, thì $n(\gamma, a) = 0$ với $a \notin U$ theo @thm:cint-homotopy, và công thức đúng với mọi đường cong đóng trong $U$. Với một hình vành khăn $A = \{ r < |z - c| < R \}$ và $r < \rho_1 < \rho_2 < R$, chu trình $C(c, \rho_2) - C(c, \rho_1)$ thỏa điều kiện, như @sec:cint-general đã chứng tỏ. Vậy với $\rho_1 < |z - c| < \rho_2$,
$$ f(z) = \frac{1}{2\pi i} \oint_{C(c, \rho_2)} \frac{f(\zeta)}{\zeta - z} \, d\zeta - \frac{1}{2\pi i} \oint_{C(c, \rho_1)} \frac{f(\zeta)}{\zeta - z} \, d\zeta . $$ {#eq:cif-annulus}
Chương 5 khai triển hai tích phân theo lũy thừa của $z - c$ và của $1/(z - c)$, như trong @thm:cif-analytic, và tìm ra chuỗi Laurent của $f$.

::: check chk:cif-general
1. Trong miền của @fig:cif-cycle, cho $\Gamma' = C(0, 2) - C(-1, 0.6)$. Có phải $n(\Gamma', a) = 0$ với mỗi $a \notin U$ không? Điều gì sai trong @eq:cif-general với $f(z) = 1/(z - 1)$?
2. Cho $f$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$. Chứng tỏ rằng $\oint_{C(0, 1)} f = \oint_{C(0, 5)} f$ từ @thm:cif-general-formula.
3. Chứng minh của @thm:cif-general-formula dùng điều kiện $n(\Gamma, a) = 0$ với $a \notin U$ ở đâu?
:::
