---
title: Đối ngẫu của $L^1$ và $L^\infty$
source: content/N7-functional-analysis/06-lp-duals-reflexivity/03-refl-l1-dual.md
source_hash: "ab45de9d"
translator: agent
reviewed_by: ""
---

Với $p = 1$, số mũ liên hợp là $q = \infty$. Đối ngẫu của $L^1$ là $L^\infty$ khi độ đo là $\sigma$-hữu hạn. Đối ngẫu của $L^\infty$ lớn hơn $L^1$, ngay cả trên $[0, 1]$.

::: theorem thm:refl-l1-dual (Đối ngẫu của $L^1$)
Cho $\mu$ là một độ đo $\sigma$-hữu hạn. Với mỗi $\varphi \in L^1(\mu)^*$ có đúng một $g \in L^\infty(\mu)$ với $\varphi = \varphi_g$, và $\lVert g \rVert_\infty = \lVert \varphi \rVert$. Vậy $g \mapsto \varphi_g$ là một đẳng cấu đẳng cự từ $L^\infty(\mu)$ lên $L^1(\mu)^*$.
:::

::: lean thm:refl-l1-dual
:::

Chứng minh là chứng minh của @thm:refl-lp-dual với một bước được thay đổi, và @exr:refl-l1-dual thực hiện nó trên $[0, 1]$. Độ đo có dấu $\nu(A) = \varphi(\mathbf{1}_A)$ và mật độ $g$ của nó được tìm như trước. Cận cho $g$ đến từ một hàm thử thuộc loại mới. Nếu $\mu\{ |g| > c \} > 0$ thì một tập con $B$ có độ đo dương hữu hạn cho hàm $f = \mu(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$, như trong chứng minh của @prop:refl-holder-norm. Khi đó $c \le \varphi(f) \le \lVert \varphi \rVert$. Với một độ đo $\sigma$-hữu hạn, ta còn cần Bước 2 của chứng minh trước, lặp lại đúng từng chữ.

Bước 3 không mở rộng được. @ex:refl-infinite-atom có $L^1(\mu)^* = \{ 0 \}$ và $L^\infty(\mu) = \mathbb{R}$, nên ở đó $g \mapsto \varphi_g$ không là đơn ánh.

## Đối ngẫu của $L^\infty[0, 1]$ lớn hơn

Trên $L^\infty$, hàm tập $A \mapsto \varphi(\mathbf{1}_A)$ vẫn cộng tính, nhưng không nhất thiết cộng tính đếm được. Một giới hạn Banach (@def:hahn-banach-limit) cho một ví dụ.

Với $f \in L^\infty[0, 1]$ và $n \ge 1$, đặt
$$ a_n(f) = n \int_0^{1/n} f(t) \, dt , $$
là trung bình của $f$ trên $[0, \frac1n]$. Khi đó $|a_n(f)| \le \lVert f \rVert_\infty$, nên dãy $a(f) = (a_n(f))$ thuộc $\ell^\infty$. Cho $L$ là một giới hạn Banach, và đặt
$$ \Lambda(f) = L \big( a(f) \big) . $$
Khi đó $\Lambda$ tuyến tính. Theo @thm:hahn-banach-limit-exists, $|\Lambda(f)| \le \lVert a(f) \rVert_\infty \le \lVert f \rVert_\infty$, và $\Lambda(f) = \lim_n a_n(f)$ mỗi khi giới hạn này tồn tại. Nếu $f$ liên tục tại $0$ thì $\Lambda(f) = f(0)$. Vậy $\Lambda$ trông giống phép lấy giá trị tại $0$, nhưng nó được định nghĩa trên các lớp hàm, mà một lớp hàm thì không có giá trị tại một điểm.

::: proposition prop:refl-linfty-dual (Đối ngẫu của $L^\infty[0, 1]$ lớn hơn $L^1$)
Phiếm hàm $\Lambda$ bị chặn trên $L^\infty[0, 1]$, với $\lVert \Lambda \rVert = 1$. Nó không bằng $\varphi_h$ với bất kỳ $h \in L^1[0, 1]$ nào. Vậy $h \mapsto \varphi_h$ ánh xạ $L^1[0, 1]$ lên một không gian con đóng thực sự của $L^\infty[0, 1]^*$.
:::

::: proof
Ta có $\lVert \Lambda \rVert \le 1$, và $\Lambda(\mathbf{1}) = 1$. Giả sử $\Lambda = \varphi_h$ với $h \in L^1$. Cho $0 < c < 1$. Với $n > 1/c$, đoạn $[0, \frac1n]$ không giao với $[c, 1]$, nên $a_n(\mathbf{1}_{[c, 1]}) = 0$, và $\Lambda(\mathbf{1}_{[c, 1]}) = 0$. Do đó $\int_c^1 h = 0$ với mỗi $c \in (0, 1)$. Khi $c \to 0$, định lý hội tụ bị trội cho $\int_0^1 h = 0$. Nhưng $\int_0^1 h = \varphi_h(\mathbf{1}) = \Lambda(\mathbf{1}) = 1$, mâu thuẫn. Ảnh của $L^1$ là đóng, vì $h \mapsto \varphi_h$ bảo toàn chuẩn và $L^1$ đầy đủ.
:::

::: lean prop:refl-linfty-dual
:::

@exr:refl-linfty-dual-hb chứng minh lại khẳng định cuối, bằng định lý Hahn-Banach và không dùng giới hạn Banach, và nó tìm khoảng cách từ $\Lambda$ đến ảnh của $L^1$.

## Độ đo cộng tính hữu hạn

Đặt $\rho(A) = \Lambda(\mathbf{1}_A)$ với mỗi tập đo được Lebesgue $A \subseteq [0, 1]$. Khi đó $\rho \ge 0$, $\rho([0, 1]) = 1$, và $\rho$ cộng tính trên các tập rời nhau. Nó triệt tiêu trên các tập có độ đo không và trên mỗi tập $[c, 1]$ với $c > 0$. Nhưng $[0, 1]$ là hợp của $\{ 0 \}$ và các khoảng $(\frac1{k + 1}, \frac1k]$ với $k \ge 1$, và mỗi tập này có $\rho = 0$. Vậy $\rho$ không cộng tính đếm được.

Mỗi phiếm hàm trên $L^\infty$ đến từ một hàm tập như vậy. Gọi $\operatorname{ba}(\mu)$ là không gian các hàm tập bị chặn và cộng tính $\lambda \colon \mathcal{A} \to \mathbb{R}$ triệt tiêu trên các tập có độ đo $\mu$ bằng không. Chuẩn của nó là biến phân toàn phần, tức cận trên đúng của $\sum_i |\lambda(A_i)|$ trên các phân hoạch hữu hạn của $\Omega$ thành các tập thuộc $\mathcal{A}$. Với một hàm đơn giản $s = \sum_i c_i \mathbf{1}_{A_i}$, đặt $\int s \, d\lambda = \sum_i c_i \lambda(A_i)$. Tích phân này mở rộng lên $L^\infty$ bằng các giới hạn đều. Hildebrandt, và cả Fichtenholz và Kantorovich, đã tìm ra định lý sau vào năm 1934, và Yosida và Hewitt nghiên cứu nó sâu hơn. Ta phát biểu nó mà không chứng minh [@hildebrandt1934; @fichtenholzkantorovich1934; @yosidahewitt1952].

::: theorem thm:refl-ba (Đối ngẫu của $L^\infty$)
Cho $\mu$ là một độ đo. Ánh xạ $\lambda \mapsto \big( f \mapsto \int f \, d\lambda \big)$ là một đẳng cấu đẳng cự từ $\operatorname{ba}(\mu)$ lên $L^\infty(\mu)^*$. Nếu $\mu$ là $\sigma$-hữu hạn thì phiếm hàm này bằng $\varphi_h$ với một $h \in L^1(\mu)$ khi và chỉ khi $\lambda$ cộng tính đếm được.
:::

::: lean thm:refl-ba
:::

Phần cuối suy ra từ @thm:radn-radon-nikodym, vì một $\lambda$ cộng tính đếm được là một độ đo có dấu với $\lambda \ll \mu$. Với độ đo đếm trên $\mathbb{N}$, không gian $L^\infty$ là $\ell^\infty$. Đối ngẫu của nó gồm các hàm cộng tính bị chặn trên các tập con của $\mathbb{N}$, và $\ell^1$ cho các hàm cộng tính đếm được. Một giới hạn Banach cho một hàm cộng tính triệt tiêu trên mỗi tập hữu hạn.

::: check chk:refl-l1-dual
1. Tìm $\Lambda(f)$ với $f(t) = t$, với $f = \mathbf{1}_{[0, 1/2]}$ và với $f = \mathbf{1}_{\mathbb{Q} \cap [0, 1]}$.
2. Cho $\mu$ là độ đo đếm trên $\mathbb{N}$. @thm:refl-lp-dual và @thm:refl-l1-dual nói gì về $\ell^p$ và $\ell^1$?
3. Giả sử $f = g$ hầu khắp nơi trên $[0, c]$ với một $c > 0$ nào đó. Chứng minh rằng $\Lambda(f) = \Lambda(g)$.
:::
