---
title: "Xích các nhân tử"
source: content/N16-ergodic-theory/11-multiple-recurrence/05-fmr-chains.md
source_hash: "ab172020"
translator: agent
reviewed_by: ""
---

Từ đây đến @sec:fmr-dichotomy hệ $(X, \mathcal{B}, \mu, T)$ là chuẩn, khả nghịch và ergodic. Mỗi σ-đại số $\mathcal{Y} \subseteq \mathcal{B}$ chứa mọi tập có độ đo không của $\mathcal{B}$. Như trong @sec:edc-factors, nó bất biến nếu $T^{-1}\mathcal{Y} = \mathcal{Y}$, sai khác các tập có độ đo không. Ta cũng hiểu $TC$ của một tập $C$ sai khác các tập có độ đo không. Nếu một kết quả cần ít hơn, ta sẽ nói rõ.

::: definition def:fmr-sz (σ-đại số SZ)
Một σ-đại số bất biến $\mathcal{Y} \subseteq \mathcal{B}$ là một *σ-đại số SZ* nếu @eq:fmr-positive đúng với mỗi $A \in \mathcal{Y}$ có $\mu(A) > 0$ và mỗi $k \ge 1$.
:::

Hai chữ cái này là viết tắt của Szemerédi. Tính chất này có một dạng cho các hàm: *σ-đại số $\mathcal{Y}$ là SZ khi và chỉ khi với mỗi hàm bị chặn $f \ge 0$ đo được theo $\mathcal{Y}$ có $\int f \, d\mu > 0$ và mỗi $k \ge 1$*
$$ \liminf_{N \to \infty} \frac1N \sum_{n=0}^{N-1} \int f \cdot U^n f \cdot U^{2n} f \cdots U^{(k-1)n} f \, d\mu > 0 . $$ {#eq:fmr-sz-functions}
Với $f = 1_A$ đây là @eq:fmr-positive. Ngược lại, cho $\mathcal{Y}$ là SZ, và cho $f$ như đã mô tả. Với một $c > 0$ nào đó, tập $A = \{ f > c \}$ có độ đo dương. Khi đó $f \ge c 1_A$, nên tích phân trong @eq:fmr-sz-functions ít nhất là $c^k \mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A)$.

Họ các tập có độ đo $0$ hoặc $1$ là một σ-đại số SZ, vì khi đó mọi tập $T^{-jn}A$ có độ đo $1$. Đây là bước 1 của kế hoạch. Mục đích của ta là chứng minh rằng $\mathcal{B}$ là SZ.

::: example ex:fmr-odometer (Một xích trong máy đếm cộng một có nhớ)
Cho $T$ cộng thêm $1$ trên các số nguyên 2-adic $x = \sum_i x_i 2^i$ với các chữ số $x_i \in \{0, 1\}$ (@def:uqe-odometer). Cho $\mathcal{Y}_m$ là σ-đại số của $m$ chữ số đầu tiên, cùng với các tập có độ đo không. Dãy $m$ chữ số đầu tiên chạy qua một chu trình gồm $2^m$ bước. Vậy với $A \in \mathcal{Y}_m$ và mỗi bội $n$ của $2^m$ độ đo trong @eq:fmr-positive là $\mu(A)$. Giới hạn dưới ít nhất là $2^{-m} \mu(A)$, và $\mathcal{Y}_m$ là SZ. Cận này dần tới $0$ khi $m \to \infty$. Tuy vậy bổ đề tiếp theo cho thấy $\mathcal{B}$ là SZ, vì hợp của các $\mathcal{Y}_m$ sinh ra $\mathcal{B}$.
:::

::: lemma lem:fmr-chain (Xích các σ-đại số SZ)
Lấy một họ khác rỗng các σ-đại số SZ sao cho trong hai phần tử bất kỳ của họ có một phần tử chứa phần tử kia. Khi đó σ-đại số $\mathcal{Y}$ do hợp của họ sinh ra là bất biến và là SZ. Để có điều này, không gian không nhất thiết phải chuẩn, và $T$ không nhất thiết phải ergodic.
:::

::: proof
*Tính bất biến.* Gọi $\mathcal{U}$ là hợp đó. Với $C \in \mathcal{U}$ các tập $T^{-1}C$ và $TC$ thuộc $\mathcal{U}$. Các tập $C$ có $T^{-1}C \in \mathcal{Y}$ và $TC \in \mathcal{Y}$ tạo thành một σ-đại số chứa $\mathcal{U}$, nên nó chứa $\mathcal{Y}$. Do đó $T^{-1}\mathcal{Y} = \mathcal{Y}$.

*Một phần tử của họ là đủ cho một tập.* Cho $A \in \mathcal{Y}$ với $\mu(A) > 0$, và cho $k \ge 1$. Hai tập bất kỳ của $\mathcal{U}$ nằm trong cùng một phần tử của họ, nên $\mathcal{U}$ chứa giao của chúng. Theo @lem:wmx-pi-dense các tổ hợp tuyến tính của các hàm $1_C$ với $C \in \mathcal{U}$ trù mật trong $L^2(X, \mathcal{Y}, \mu)$. Lấy một tổ hợp $g$ như vậy với $\lVert 1_A - g \rVert^2 < \frac{\mu(A)}{8k^2}$. Nó dùng hữu hạn tập, nên nó đo được theo một phần tử $\mathcal{Y}'$ của họ. Hàm $f = \mathbb{E}[1_A \mid \mathcal{Y}']$ là điểm của $L^2(X, \mathcal{Y}', \mu)$ gần $1_A$ nhất. Vậy
$$ \lVert 1_A - f \rVert^2 \le \lVert 1_A - g \rVert^2 < \frac{\mu(A)}{8 k^2} . $$ {#eq:fmr-chain-near}

*Một tập của phần tử này.* Đặt $B = \{ f > 1 - \frac{1}{2k} \}$. Tập này thuộc $\mathcal{Y}'$. Trên $A \setminus B$ ta có $\lvert 1_A - f \rvert \ge \frac{1}{2k}$. Vậy $\mu(A \setminus B) \le 4k^2 \lVert 1_A - f \rVert^2 \le \frac12 \mu(A)$, và $\mu(B) \ge \frac12 \mu(A) > 0$.

*Các lần quay lại.* Cho $n \ge 0$ và đặt $W = B \cap T^{-n}B \cap \dots \cap T^{-(k-1)n}B$, một tập của $\mathcal{Y}'$. Theo @prop:edc-equivariance ta có $\mathbb{E}[1_{T^{-jn}A} \mid \mathcal{Y}'] = f \circ T^{jn}$. Trên $W$ hàm này lớn hơn $1 - \frac{1}{2k}$ với mỗi $j < k$. Do đó $\mu(W \setminus T^{-jn}A) = \int_W (1 - f \circ T^{jn}) \, d\mu \le \frac{1}{2k} \mu(W)$. Cả $k$ tập $W \setminus T^{-jn}A$ cộng lại có độ đo không quá một nửa độ đo của $W$. Vậy
$$ \mu\big( A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A \big) \ge \tfrac12 \, \mu\big( B \cap T^{-n}B \cap \dots \cap T^{-(k-1)n}B \big) . $$ {#eq:fmr-chain-half}
Vì $\mathcal{Y}'$ là SZ, giới hạn dưới của các trung bình của vế phải là dương.
:::

Họ này có thể không đếm được. Phần tử $\mathcal{Y}'$ phụ thuộc vào $A$ và vào $k$, và ta không được một cận dưới chung cho mọi $A$. Đó là lý do định nghĩa chỉ đòi hỏi một giới hạn dưới dương.

::: check chk:fmr-chains
1. Giả sử chính $A$ thuộc $\mathcal{Y}'$. Khi đó $f$ và $B$ là gì, và @eq:fmr-chain-half nói gì?
2. Trong @ex:fmr-odometer cho $A$ là tập các $x$ có $x_0 = 1$. Tính giới hạn trong @eq:fmr-positive với mỗi $k \ge 2$.
3. Nếu ta lấy $B = \{ f > \frac12 \}$, chứng minh hỏng ở đâu với $k = 3$?
:::
