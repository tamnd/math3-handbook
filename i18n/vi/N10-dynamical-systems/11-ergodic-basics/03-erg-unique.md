---
title: Tính ergodic duy nhất
source: content/N10-dynamical-systems/11-ergodic-basics/03-erg-unique.md
source_hash: "b27e7ff6"
translator: agent
reviewed_by: ""
---

Các trung bình của phép quay vàng trong @fig:erg-opening dần tới $\int_0^1 \cos 2\pi x \, dx$ từ mọi điểm đầu, và @eq:erg-rotation-sum chặn sai số bởi $1.0729/n$ tại mọi điểm đầu cùng một lúc. Ánh xạ nhân đôi có một điểm bất động và một chu trình chu kỳ $2$, nên nó có hai tích phân bất biến khác nhau tại $\cos 2\pi x$, và các trung bình của nó phụ thuộc vào điểm đầu. Sự khác biệt nằm ở số các tích phân bất biến.

::: definition def:erg-uniquely-ergodic (Ánh xạ ergodic duy nhất)
Một ánh xạ liên tục $f$ của một không gian mêtric compact là **ergodic duy nhất** khi nó có đúng một tích phân bất biến.
:::

Theo @thm:erg-krylov-bogolyubov, nó luôn có ít nhất một tích phân bất biến. Một ánh xạ có hai quỹ đạo tuần hoàn không bao giờ là ergodic duy nhất, theo @prop:erg-periodic-integral. Vậy ánh xạ nhân đôi, $L$ và $S$ không ergodic duy nhất.

::: theorem thm:erg-unique-uniform (Sự hội tụ đều của các trung bình)
Cho $f$ ergodic duy nhất với tích phân bất biến $J$. Khi đó với mọi $\varphi \in C(X)$
$$ \max_{x \in X} \bigl| A_n \varphi(x) - J(\varphi) \bigr| \to 0 \qquad (n \to \infty) . $$
Ngược lại, nếu với mọi $\varphi \in C(X)$ các trung bình $A_n \varphi$ hội tụ đều tới một hằng số, thì $f$ ergodic duy nhất.
:::

::: proof
Giả sử sự hội tụ không xảy ra với một $\varphi$ nào đó. Khi đó có $\varepsilon > 0$, các điểm $x_i$ và $n_i \to \infty$ với $|A_{n_i} \varphi(x_i) - J(\varphi)| \ge \varepsilon$ với mọi $i$. Theo @thm:erg-krylov-bogolyubov, một dãy con của các phiếm hàm $\psi \mapsto A_{n_i} \psi(x_i)$ hội tụ tới một tích phân bất biến $J'$, và $|J'(\varphi) - J(\varphi)| \ge \varepsilon$. Vậy $J' \ne J$, trái với giả thiết.

Với chiều ngược lại, cho $A_n \varphi$ dần đều tới hằng số $c(\varphi)$, và cho $J$ là một tích phân bất biến bất kỳ. Theo tính tuyến tính và tính bất biến, $J(A_n \varphi) = \frac1n \sum_{k<n} J(\varphi \circ f^k) = J(\varphi)$. Ngoài ra $|J(A_n \varphi) - c(\varphi)| \le \|A_n \varphi - c(\varphi)\| \to 0$. Vậy $J(\varphi) = c(\varphi)$ với mọi $\varphi$, và $J$ được xác định duy nhất.
:::

Sự hội tụ đều là phần mạnh của định lý. Các trung bình hội tụ tại mọi điểm, không có điểm đầu ngoại lệ nào, và tốc độ không phụ thuộc vào điểm đầu.

::: theorem thm:erg-rotation (Các phép quay vô tỉ là ergodic duy nhất)
Cho $\alpha$ vô tỉ. Phép quay $R_\alpha$ của $\mathbb{S}$ là ergodic duy nhất, với tích phân bất biến $\varphi \mapsto \int_0^1 \varphi(x) \, dx$. Vậy $A_n \varphi \to \int_0^1 \varphi \, dx$ đều, với mọi $\varphi \in C(\mathbb{S})$.
:::

::: proof
Tích phân này bất biến, như đã nhận xét sau @def:erg-invariant-integral. Cho $J$ là một tích phân bất biến bất kỳ, mở rộng cho các hàm phức bởi $J(u + iv) = J(u) + i J(v)$. Với $k \ne 0$, $e_k \circ R_\alpha = e^{2\pi i k \alpha} e_k$, nên tính bất biến cho $J(e_k) = e^{2\pi i k \alpha} J(e_k)$. Vì $k\alpha$ không phải là số nguyên, $e^{2\pi i k \alpha} \ne 1$ và $J(e_k) = 0$. Ngoài ra $J(e_0) = J(1) = 1$. Vậy $J(P) = \int_0^1 P \, dx$ với mọi đa thức lượng giác $P = \sum_{|k| \le m} c_k e_k$.

Một hàm thực $\varphi \in C(\mathbb{S})$ là một hàm liên tục tuần hoàn chu kỳ $1$. Theo @cor:sw-trigonometric, áp dụng cho $\varphi(t/2\pi)$, với mỗi $\varepsilon > 0$ có một đa thức lượng giác thực $P$ với $\|\varphi - P\| < \varepsilon$. Khi đó
$$ \Bigl| J(\varphi) - \int_0^1 \varphi \, dx \Bigr| \le \bigl| J(\varphi - P) \bigr| + \Bigl| \int_0^1 (P - \varphi) \, dx \Bigr| \le 2\varepsilon . $$
Vậy $J$ là tích phân. Phần còn lại là @thm:erg-unique-uniform.
:::

Với một đa thức lượng giác, sai số có chặn tường minh $\sum_{k \ne 0} |c_k| / (n |\sin \pi k \alpha|)$ từ @eq:erg-rotation-sum. Chặn này nhỏ khi $k\alpha$ ở xa các số nguyên với các $k$ có mặt. Với một $\varphi$ tổng quát, định lý không cho tốc độ nào.

Khi $\alpha = p/q$, mọi điểm đều tuần hoàn với chu kỳ $q$, và mỗi quỹ đạo cho một tích phân bất biến riêng. Phép quay $R_{1/4}$ của @chk:erg-averages có giới hạn $0$ từ $x = 0$, nhưng $\varphi(x) = \cos 8\pi x$ có giới hạn $1$ tại đó và tích phân $0$.

::: pitfall pit:erg-continuous
@thm:erg-rotation nói về các hàm liên tục. Cho $\varphi$ bằng $1$ trên tập đếm được $\{k\alpha \bmod 1 : k \ge 0\}$ và bằng $0$ ở các chỗ khác. Dọc theo quỹ đạo của $0$, mọi trung bình đều bằng $1$, trong khi tích phân Riemann của $\varphi$, nếu tồn tại, sẽ bằng $0$. Hàm $\varphi$ này không khả tích Riemann, và không tích phân bất biến nào nhìn thấy nó. Các hàm chỉ thị của các khoảng có dáng điệu tốt hơn, và @sec:erg-weyl xét chúng.
:::

Tính ergodic duy nhất không cần các quỹ đạo trù mật. Ánh xạ $x \mapsto x/2$ của $[0, 1]$ có mọi quỹ đạo dần tới $0$, và tích phân bất biến duy nhất của nó là $\varphi \mapsto \varphi(0)$ (@exr:erg-unique-not-minimal).

::: check chk:erg-unique
1. Ánh xạ đồng nhất của một không gian một điểm có ergodic duy nhất không? Của một không gian hai điểm thì sao?
2. Với những $\alpha$ nào thì $\varphi \mapsto \varphi(0)$ là một tích phân bất biến của $R_\alpha$?
3. Cho $f$ ergodic duy nhất với tích phân $J$, và cho $\varphi \ge 0$ với $J(\varphi) = 0$. Chứng minh rằng $A_n \varphi \to 0$ đều.
:::
