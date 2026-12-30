---
title: "Định lý bất biến miền"
source: content/G27-dimension-and-continua/01-peano-curves/07-pean-domain.md
source_hash: "0b5e8feb"
translator: agent
reviewed_by: ""
---

Một đường cong lấp đầy làm tăng chiều. Một đơn ánh không thể làm điều đó giữa hai không gian Euclid có cùng chiều: nó ánh xạ các tập mở thành các tập mở. Đây là [[invariance-of-domain|định lý bất biến miền]]. G5 chứng minh nó bằng đồng điều (@thm:exc-invariance-domain). Ở đây ta chứng minh nó từ định lý Brouwer ở Mục 1.6, theo Tao [@tao2011a]. Chứng minh cần thêm một sự kiện: một ánh xạ Lipschitz không thể lấp đầy không gian.

Trong mục này, $\lvert y \rvert_\infty = \max_i \lvert y_i \rvert$ là chuẩn sup trên $\mathbb{R}^n$, và $\lvert y \rvert$ là chuẩn Euclid.

::: lemma lem:pean-thin-image (Ảnh Lipschitz của biên một khối lập phương thì mỏng) {lean="none: this library has not stated it yet"}
Cho $Z$ là biên của một khối lập phương trong $\mathbb{R}^n$, với $n \ge 1$, và cho $P \colon Z \to \mathbb{R}^n$ thỏa $\lvert P(y) - P(z) \rvert_\infty \le L \lvert y - z \rvert_\infty$. Khi đó $P(Z)$ không chứa tập mở khác rỗng nào.
:::

::: proof
Cho khối lập phương có cạnh $s$. Biên của nó là hợp của $2n$ mặt, mỗi mặt là một khối lập phương $n - 1$ chiều. Với $m \ge 1$, cắt mỗi mặt thành $m^{n-1}$ khối lập phương cạnh $s / m$. Ảnh của mỗi mảnh nằm trong một khối lập phương cạnh $L s / m$. Giả sử $P(Z)$ chứa một khối lập phương $R$ cạnh $a > 0$, và cắt $R$ thành $m^n$ khối lập phương cạnh $a / m$. Mỗi khối như vậy gặp $P(Z)$, nên nó gặp một trong $2n m^{n-1}$ khối lập phương ảnh. Trên mỗi trục, một đoạn có độ dài $L s / m$ gặp nhiều nhất $k = L s / a + 2$ đoạn có độ dài $a / m$. Vậy mỗi khối lập phương ảnh gặp nhiều nhất $k^n$ khối lập phương nhỏ của $R$. Do đó $m^n \le 2n \, m^{n-1} k^n$, tức là $m \le 2n k^n$, với mọi $m$. Điều này sai khi $m$ lớn.
:::

::: theorem thm:pean-domain (Bất biến miền) {lean="none: this library has not stated it yet"}
Cho $U \subseteq \mathbb{R}^n$ là tập mở, và cho $f \colon U \to \mathbb{R}^n$ liên tục và đơn ánh. Khi đó $f(U)$ mở, và $f$ là một phép đồng phôi từ $U$ lên $f(U)$.
:::

::: proof
*Quy về.* Chỉ cần chỉ ra: với mỗi quả cầu Euclid đóng $B \subseteq U$, ảnh của tâm của $B$ là một điểm trong của $f(B)$. Khi đó $f(U)$ mở, và $f(V)$ cũng mở với mỗi tập mở $V \subseteq U$, nên song ánh mở liên tục $f \colon U \to f(U)$ là một phép đồng phôi. Sau một phép tịnh tiến và một phép co giãn, $B = D^n$ với tâm $0$. Đặt $h = f|_{D^n}$, $K = h(D^n)$ và $y_0 = h(0)$. Theo @thm:tcpt-homeomorphism, $h \colon D^n \to K$ là một phép đồng phôi. Cho $g \colon K \to D^n$ là ánh xạ ngược của nó. Lưu ý rằng $g(y) = 0$ chỉ khi $y = y_0$. Giả sử $y_0$ không phải là một điểm trong của $K$.

*Bước 1.* Tập $K$ compact, nên đóng, và $\mathbb{R}^n$ chuẩn tắc. Theo @thm:ury-tietze, áp dụng cho từng tọa độ, $g$ mở rộng được thành một ánh xạ $G \colon \mathbb{R}^n \to [-1, 1]^n$. Vì $G(y_0) = 0$, có $\varepsilon > 0$ với $\lvert G(y) \rvert \le \tfrac{1}{10}$ mỗi khi $\lvert y - y_0 \rvert_\infty \le 2 \varepsilon$. Chọn $c \notin K$ với $\lvert c - y_0 \rvert_\infty < \varepsilon$. Cho $Q_c = \{ y : \lvert y - c \rvert_\infty \le \varepsilon \}$, một khối lập phương chứa $y_0$, và đặt

$$ \Sigma_1 = \{ y \in K : \lvert y - c \rvert_\infty \ge \varepsilon \}, \qquad \Sigma_2 = \partial Q_c, \qquad \Sigma = \Sigma_1 \cup \Sigma_2 . $$

Điểm $y_0$ không nằm trong $\Sigma_1$, nên $g$ không có không điểm trên tập compact $\Sigma_1$. Đặt $\delta = \min \{ \tfrac{1}{10}, \min_{\Sigma_1} \lvert g \rvert \}$, với $\delta = \tfrac{1}{10}$ nếu $\Sigma_1 = \varnothing$.

*Bước 2.* Theo @ex:sw-lipschitz, áp dụng cho từng tọa độ với sai số $\delta / (4 \sqrt{n})$ trên không gian mêtric compact $\Sigma$, có một ánh xạ Lipschitz $P \colon \Sigma \to \mathbb{R}^n$ với $\lvert P - G \rvert < \delta / 4$ trên $\Sigma$. Theo @lem:pean-thin-image, $P(\Sigma_2)$ không chứa quả cầu $\lvert v \rvert < \delta / 4$, nên ta có thể chọn $v$ trong quả cầu này với $v \notin P(\Sigma_2)$. Đặt $\Psi = P - v$. Khi đó $\lvert \Psi - G \rvert < \delta / 2$ trên $\Sigma$. Ánh xạ $\Psi$ không có không điểm trên $\Sigma_2$, theo cách chọn $v$, và không có không điểm trên $\Sigma_1$, vì ở đó $\lvert \Psi \rvert > \lvert g \rvert - \delta / 2 \ge \delta / 2$.

*Bước 3.* Định nghĩa $\Phi \colon K \to \Sigma$ bởi $\Phi(y) = y$ nếu $\lvert y - c \rvert_\infty \ge \varepsilon$, và

$$ \Phi(y) = c + \varepsilon \, \frac{y - c}{\lvert y - c \rvert_\infty} \qquad \text{nếu } \lvert y - c \rvert_\infty \le \varepsilon . $$

Định nghĩa này có nghĩa vì $c \notin K$, hai quy tắc trùng nhau tại những điểm có $\lvert y - c \rvert_\infty = \varepsilon$, và $\Phi$ liên tục theo @thm:tmap-pasting. Với $y \in K \cap Q_c$, cả $y$ và $\Phi(y)$ đều nằm trong $Q_c$, nên chúng cách $y_0$ không quá $2 \varepsilon$ theo chuẩn sup.

*Bước 4.* Ánh xạ $\widetilde{G} = \Psi \circ \Phi \colon K \to \mathbb{R}^n$ không có không điểm. Ta so sánh nó với $g = G|_K$. Nếu $y \in \Sigma_1$, thì $\lvert \widetilde{G}(y) - g(y) \rvert = \lvert \Psi(y) - G(y) \rvert < \delta / 2$. Nếu $y \in K \cap Q_c$, thì

$$ \lvert \widetilde{G}(y) - g(y) \rvert \le \lvert \Psi(\Phi(y)) - G(\Phi(y)) \rvert + \lvert G(\Phi(y)) \rvert + \lvert G(y) \rvert < \tfrac{1}{20} + \tfrac{1}{10} + \tfrac{1}{10} < 1 . $$

*Bước 5.* Đặt $F(x) = x - \widetilde{G}(h(x))$ với $x \in D^n$. Vì $x = g(h(x))$, ta được $\lvert F(x) \rvert = \lvert g(h(x)) - \widetilde{G}(h(x)) \rvert < 1$. Vậy $F$ ánh xạ $D^n$ vào $D^n$, và theo @cor:pean-brouwer, nó có một điểm bất động $x$. Khi đó $\widetilde{G}(h(x)) = 0$, điều này không thể xảy ra. Vậy $y_0$ là một điểm trong của $K$.
:::

Đây là ý tưởng của chứng minh. Nếu $y_0$ nằm ở rìa của $K$, ta có thể đẩy $K$ ra khỏi một khối lập phương nhỏ gần $y_0$. Khi đó một thay đổi nhỏ sẽ biến $g$ thành một ánh xạ không có không điểm. Định lý Brouwer nói rằng một ánh xạ gần $g$ phải có một không điểm.

::: corollary cor:pean-invariance-dimension (Tính bất biến của số chiều) {lean="none: this library has not stated it yet"}
Nếu $m \ne n$, thì không có tập con mở nào của $\mathbb{R}^m$ đồng phôi với một tập con mở của $\mathbb{R}^n$.
:::

::: proof
Cho $m < n$, cho $U \subseteq \mathbb{R}^n$ và $V \subseteq \mathbb{R}^m$ là các tập mở khác rỗng, và cho $\varphi \colon U \to V$ là một phép đồng phôi. Hợp nó với ánh xạ $\mathbb{R}^m \to \mathbb{R}^n$, $y \mapsto (y, 0)$. Kết quả là một đơn ánh liên tục từ $U$ vào $\mathbb{R}^n$ có ảnh nằm trong siêu phẳng $x_n = 0$, nên ảnh này không mở. Điều này mâu thuẫn với @thm:pean-domain.
:::

Vậy chiều là một bất biến tôpô của các tập mở trong không gian Euclid. Một ánh xạ liên tục có thể làm tăng chiều, như đường cong Hilbert, nhưng một phép đồng phôi không thể thay đổi nó. Chương 4 và Chương 5 biến điều này thành một định nghĩa của chiều cho mọi compactum.

::: check chk:pean-domain
1. Chứng minh của @thm:pean-domain dùng giả thiết $f$ đơn ánh ở đâu?
2. Hãy cho một đơn ánh liên tục từ khoảng mở $(0, 1)$ vào $\mathbb{R}^2$. Vì sao điều này không mâu thuẫn với @thm:pean-domain?
3. Trong @lem:pean-thin-image, điều gì hỏng nếu ta thay $P$ bằng đường cong Hilbert, xem như một ánh xạ từ $I$ lên $I^2$?
:::
