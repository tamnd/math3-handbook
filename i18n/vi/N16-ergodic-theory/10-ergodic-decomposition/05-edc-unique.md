---
title: "Chỉ có một cách"
source: content/N16-ergodic-theory/10-ergodic-decomposition/05-edc-unique.md
source_hash: "387a8a28"
translator: agent
reviewed_by: ""
---

Cùng một độ đo $\mu$ có thể là trung bình của các độ đo ergodic theo một cách khác không? Để đặt câu hỏi này cho vô hạn độ đo, ta cần một độ đo trên một tập các độ đo.

Cho $\mathcal{M}(X)$ là tập các độ đo xác suất trên $\mathcal{B}$, với σ-đại số nhỏ nhất mà mọi ánh xạ $\nu \mapsto \nu(A)$ với $A \in \mathcal{B}$ đều đo được. Khi đó $\nu \mapsto \int f \, d\nu$ đo được với mỗi hàm đo được bị chặn $f$. Cho $\mathcal{E}(X, T)$ là tập các độ đo $\nu \in \mathcal{M}(X)$ được $T$ bảo toàn và làm cho $T$ là ergodic. Với một độ đo xác suất $P$ trên $\mathcal{M}(X)$, *trung bình* của $P$ là độ đo $\mu(A) = \int \nu(A) \, dP(\nu)$. Khi đó ta cũng có $\int f \, d\mu = \int \big( \int f \, d\nu \big) dP(\nu)$ với $f$ đo được bị chặn.

::: proposition prop:edc-unique (Phân tích là duy nhất)
Cho $X$ là một không gian chuẩn và $T : X \to X$ đo được.

1. Tập $\mathcal{E}(X, T)$ đo được trong $\mathcal{M}(X)$.
2. Cho $T$ bảo toàn $\mu$, và cho $\mu_x$ là các độ đo có điều kiện của $\mathcal{I}$. Ảnh của $\mu$ qua ánh xạ $x \mapsto \mu_x$ là một độ đo xác suất $P$ trên $\mathcal{M}(X)$ với $P(\mathcal{E}(X, T)) = 1$ và có trung bình $\mu$.
3. Độ đo $P$ này là độ đo duy nhất có hai tính chất đó.
:::

::: proof
Cho $D \subseteq C(K)$ đếm được và trù mật như trước.

*Phần 1.* Độ đo $\nu$ bất biến khi và chỉ khi $\int f \circ T \, d\nu = \int f \, d\nu$ với mọi $f \in D$. Ở đây chỉ có đếm được điều kiện, và mỗi điều kiện đo được. Với $\nu$ bất biến, đoạn cuối của chứng minh của @thm:edc-ergodic-decomposition cho thấy: nếu $A_N f \to \int f \, d\nu$ trong $L^2(\nu)$ với mọi $f \in D$, thì $\nu$ ergodic. Chiều ngược lại là @thm:bkh-von-neumann. Vậy với $\nu$ bất biến, tính ergodic có nghĩa là $\int \lvert A_N f \rvert^2 \, d\nu - ( \int f \, d\nu )^2 \to 0$ khi $N \to \infty$ với mọi $f \in D$. Mỗi số hạng là một hàm đo được của $\nu$, nên $\mathcal{E}(X, T)$ đo được.

*Phần 2.* Ánh xạ $x \mapsto \mu_x$ đo được, vì mỗi $x \mapsto \mu_x(A)$ đo được. Phần còn lại là @thm:edc-ergodic-decomposition.

*Phần 3.* Cho $Q$ có hai tính chất đó. Cho $G$ là tập các $x$ với $A_N f(x) \to \int f \, d\mu_x$ với mọi $f \in D$. Khi đó $\mu(G) = 1$ theo @thm:bkh-birkhoff. Vì $\mu$ là trung bình của $Q$, ta có $\nu(G) = 1$ với $Q$-hầu mọi $\nu$. Lấy một $\nu$ như vậy mà cũng ergodic. Với $\nu$-hầu mọi $x$ các trung bình $A_N f(x)$ với $f \in D$ hội tụ tới $\int f \, d\nu$, theo @thm:bkh-birkhoff cho $\nu$, và hội tụ tới $\int f \, d\mu_x$. Vậy $\mu_x = \nu$ với $\nu$-hầu mọi $x$. Với mỗi hàm đo được bị chặn $F$ trên $\mathcal{M}(X)$ điều này cho
$$ \int F(\mu_x) \, d\mu(x) = \int \Big( \int F(\mu_x) \, d\nu(x) \Big) dQ(\nu) = \int F(\nu) \, dQ(\nu) . $$ {#eq:edc-law}
Vế trái là $\int F \, dP$. Vậy $Q = P$.
:::

@fig:edc-simplex cho thấy trường hợp có ba độ đo ergodic.

::: figure fig:edc-simplex {fig=n16-edc-simplex width=0.95 panels=2}
Trái: một hệ với ba độ đo ergodic $\nu_1, \nu_2, \nu_3$. Độ đo $\mu$ là trọng tâm của chúng chỉ với một cách chọn các trọng số. Phải: trong một hình vuông, tâm có hai cách biểu diễn qua các đỉnh. Vậy một hình vuông không phải là tập các độ đo bất biến của một ánh xạ.
:::

Với một ánh xạ liên tục của một không gian mêtric compact, theo @thm:uqe-extreme các độ đo ergodic là các [[extreme-point-convex|điểm cực biên]] của $M(X, T)$. Định lý Choquet nói rằng trong một tập lồi compact mêtric hóa được, mỗi điểm là trung bình của một độ đo xác suất trên các điểm cực biên [@phelps2001, Chapter 3]. Với các độ đo bất biến, độ đo này là duy nhất.

::: example ex:edc-coins (Một hỗn hợp của hai đồng xu)
Hãy lấy một trong hai đồng xu, mỗi đồng với xác suất $\frac12$. Một đồng có xác suất ra mặt ngửa là $0.3$ và đồng kia là $0.6$. Sau đó tung đồng xu này mãi mãi. Phân phối $\mu$ trên $\{0, 1\}^{\mathbb{N}}$ là $\frac12 (\nu_{0.3} + \nu_{0.6})$, trong đó $\nu_p$ là độ đo Bernoulli với $\nu_p(x_0 = 1) = p$. Phép dịch bảo toàn $\mu$, và mỗi $\nu_p$ là ergodic (@prop:mps-bernoulli-ergodic), nên $\nu_{0.3}$ và $\nu_{0.6}$ là các phần ergodic. Lần tung thứ nhất ra mặt ngửa với xác suất $0.45$. Cả hai lần tung đầu ra mặt ngửa với xác suất $\frac12 (0.09 + 0.36) = 0.225$, và số này lớn hơn $0.45^2 = 0.2025$. Vậy các lần tung không độc lập. Trong @fig:edc-coins tỉ lệ các mặt ngửa cho thấy đồng xu nào đã được lấy.
:::

::: figure fig:edc-coins {fig=n16-edc-coins width=0.85}
Đây là 200 dãy của hỗn hợp trong @ex:edc-coins, cùng với tỉ lệ các mặt ngửa sau $n$ lần tung. Các đường cong đi tới $0.3$ và $0.6$, và không đường nào đi tới trung bình $0.45$.
:::

Cho $\mu$ là một độ đo trên $\{0, 1\}^{\mathbb{N}}$ không thay đổi dưới các hoán vị hữu hạn của các vị trí. Theo định lý de Finetti (@prop:mconv-de-finetti) nó là một trung bình của các $\nu_\theta$ với $0 \le \theta \le 1$. Mọi $\nu_\theta$ đều ergodic đối với phép dịch, nên theo @prop:edc-unique chúng là các phần ergodic của $\mu$.

Entropy cũng tương thích với phân tích này. Trường hợp có hai phần là @exr:kse-affine.

::: proposition prop:edc-entropy (Entropy là trung bình trên các phần)
Với một hệ chuẩn có các phần ergodic $\mu_x$ ta có $h_\mu(T) = \int h_{\mu_x}(T) \, d\mu(x)$.
:::

Điều này được chứng minh trong @exr:edc-entropy.

::: check chk:edc-unique
1. Cho $\mu = \frac12(\nu_{0.3} + \nu_{0.6})$ như trong @ex:edc-coins. Độ đo $P$ của @prop:edc-unique là gì, và entropy của $\mu$ tính bằng bit là bao nhiêu?
2. Hai độ đo ergodic $\nu \ne \nu'$ thỏa mãn $\frac12(\nu + \nu') = \frac12(\rho + \rho')$ với $\rho$ và $\rho'$ ergodic. Suy ra được điều gì?
3. Hỗn hợp của hai đồng xu có phải là một độ đo Bernoulli với một $p$ nào đó không?
:::
