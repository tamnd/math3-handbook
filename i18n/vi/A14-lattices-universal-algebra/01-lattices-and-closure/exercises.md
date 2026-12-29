---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/exercises.md
source_hash: "cea8b626"
translator: agent
reviewed_by: ""
---

::: exercise exr:ltc-divisors-join {level=1}
Trong dàn các ước của $60$, sắp thứ tự theo quan hệ chia hết, tính $6 \vee 10$, $6 \wedge 10$, $4 \vee 6$ và $15 \wedge 20$. Sau đó tìm mọi cặp ước $\{a, b\}$ với $a \vee b = 60$ và $a \wedge b = 1$.
:::

::: exercise exr:ltc-union-subgroups {level=1}
Cho $H$ và $K$ là các nhóm con của một nhóm $G$. Chứng minh rằng $H \cup K$ là một nhóm con khi và chỉ khi $H \subseteq K$ hoặc $K \subseteq H$. Suy ra rằng $H \vee K = H \cup K$ trong $\operatorname{Sub}(G)$ chỉ khi $H$ và $K$ so sánh được.
:::

::: exercise exr:ltc-finite-complete {level=1}
Chứng minh rằng mỗi dàn hữu hạn là đầy đủ.
:::

::: exercise exr:ltc-order-bijection {level=1}
Cho $\mathbf{2} \times \mathbf{2}$ là tập $\{0, 1\}^2$ với thứ tự theo tọa độ, và cho $\mathbf{4}$ là xích $0 < 1 < 2 < 3$. Tìm mọi song ánh bảo toàn thứ tự từ $\mathbf{2} \times \mathbf{2}$ lên $\mathbf{4}$, và chứng minh rằng không song ánh nào trong số đó là một đẳng cấu dàn.
:::

::: exercise exr:ltc-closed-sets {level=2}
Cho $T$ là một không gian tôpô. Chứng minh rằng các tập đóng của nó, sắp thứ tự theo bao hàm, tạo thành một dàn đầy đủ, với $\bigwedge \mathcal{S} = \bigcap \mathcal{S}$ và $\bigvee \mathcal{S} = \overline{\bigcup \mathcal{S}}$. Chứng minh rằng hội của hữu hạn tập đóng là hợp của chúng. Trong $\mathbb{R}$, tìm hội của các tập đóng $[1/n, 1]$ với $n \ge 1$.
:::

::: exercise exr:ltc-equivalence-relations {level=2}
Cho $X$ là một tập. Chứng minh rằng các quan hệ tương đương trên $X$, xem như các tập con của $X \times X$, tạo thành một hệ tập đóng trên $X \times X$. Vậy chúng tạo thành một dàn đầy đủ. Cho $\theta$ và $\varphi$ là các quan hệ tương đương. Chứng minh rằng hội của chúng là tập các cặp $(x, y)$ sao cho có một dãy $x = z_0, z_1, \dots, z_n = y$ trong đó mỗi cặp $(z_{i-1}, z_i)$ nằm trong $\theta \cup \varphi$.
:::

::: exercise exr:ltc-fixed-not-sublattice {level=2}
Trên $\mathcal{P}(\{1, 2, 3\})$, đặt $f(A) = A$ nếu $A$ có ít nhất hai phần tử, và $f(A) = \varnothing$ trong trường hợp còn lại. Chứng minh rằng $f$ bảo toàn thứ tự, tìm $\operatorname{Fix} f$, và chứng minh rằng $\operatorname{Fix} f$ không là một dàn con. Sau đó cho $g$ là một ánh xạ bảo toàn thứ tự của một dàn $L$ với $x \le g(x)$ với mỗi $x$. Chứng minh rằng $a \wedge b$ là một điểm bất động của $g$ khi $a$ và $b$ là điểm bất động.
:::

::: exercise exr:ltc-compact-subgroups {level=2}
Cho $G$ là một nhóm. Chứng minh rằng các phần tử compact của $\operatorname{Sub}(G)$ là các nhóm con hữu hạn sinh. Sau đó chứng minh rằng mỗi nhóm con hữu hạn sinh của nhóm cộng $\mathbb{Q}$ là cyclic, nên các phần tử compact của $\operatorname{Sub}(\mathbb{Q})$ là các nhóm con $\langle \{q\} \rangle$.
:::

::: exercise exr:ltc-unit-interval {level=2}
Chứng minh rằng xích $[0, 1]$ là một dàn đầy đủ, rằng $0$ là phần tử compact duy nhất của nó, và rằng nó không là dàn đại số.
:::

::: exercise exr:ltc-count-closure {level=2 compute=true}
Viết một chương trình liệt kê các họ tập con của $\{1, \dots, n\}$ và giữ lại các hệ tập đóng. Kiểm tra rằng nó tìm ra $1$, $2$, $7$ và $61$ hệ tập đóng với $n = 0, 1, 2, 3$. Với $n \le 3$, đếm các toán tử bao đóng trên $\{1, \dots, n\}$ trực tiếp từ ba điều kiện của @def:ltc-closure-operator, và so sánh. Trường hợp $n = 4$ mất bao lâu?
:::

::: exercise exr:ltc-antichain-completion {level=2}
Cho $P$ là một phản xích có $n$ phần tử. Chứng minh rằng $\operatorname{DM}(P)$ có $n + 2$ phần tử khi $n \ge 2$. Nó có bao nhiêu phần tử khi $n = 0$ và khi $n = 1$?
:::

::: exercise exr:ltc-schroder-bernstein {level=3}
Cho $f : A \to B$ và $g : B \to A$ là các đơn ánh, và cho $\Phi(X) = A \setminus g(B \setminus f(X))$ như trong @eq:ltc-sb-map. Đặt $C_0 = A \setminus g(B)$ và $C_{n+1} = g(f(C_n))$. Chứng minh rằng $\Phi(X) = C_0 \cup g(f(X))$ với mỗi $X \subseteq A$. Chứng minh rằng điểm bất động nhỏ nhất của $\Phi$ là $C = \bigcup_{n \ge 0} C_n$, tập mà F1 dùng trong chứng minh của nó (@thm:schroeder-bernstein).
:::

::: exercise exr:ltc-finite-algebraic {level=3}
Chứng minh rằng mỗi toán tử bao đóng trên một tập hữu hạn là đại số. Sau đó cho $L$ là một dàn đầy đủ. Chứng minh rằng mỗi phần tử của $L$ là compact khi và chỉ khi $L$ không có dãy vô hạn $a_1 < a_2 < a_3 < \cdots$. Có thể dùng tiên đề chọn phụ thuộc (@def:cho-dependent-choice).
:::

::: exercise exr:ltc-transfinite {level=3}
Cho $L$ là một dàn đầy đủ, và cho $f : L \to L$ bảo toàn thứ tự. Bằng đệ quy siêu hạn (@thm:tfr-recursion), định nghĩa $x_0 = 0$, $x_{\alpha + 1} = f(x_\alpha)$, và $x_\lambda = \bigvee_{\alpha < \lambda} x_\alpha$ với một số thứ tự giới hạn $\lambda$.

1. Chứng minh rằng $x_\alpha \le x_\beta$ với $\alpha \le \beta$, và rằng $x_\alpha \le a$ với mỗi điểm bất động $a$ của $f$.
2. Dùng số Hartogs của $L$ (@def:crd-hartogs) để chứng minh rằng $x_{\alpha + 1} = x_\alpha$ với một số thứ tự $\alpha$ nào đó.
3. Suy ra rằng $x_\alpha$ là điểm bất động nhỏ nhất của $f$.
:::

::: exercise exr:ltc-davis {level=4 source=davis1955}
Bài tập này chứng minh chiều ngược lại của @thm:ltc-knaster-tarski, do Anne C. Davis: một dàn mà trong đó mỗi ánh xạ bảo toàn thứ tự có một điểm bất động là dàn đầy đủ [@davis1955, Theorem 2]. Các bước đi theo kế hoạch của chứng minh của Davis; các chi tiết ở đây là của chúng tôi. Dùng tiên đề chọn.

1. Cho $L$ là một dàn trong đó mỗi xích được sắp tốt có một hội; xích rỗng cũng được tính, nên $L$ có một phần tử nhỏ nhất. Chứng minh rằng $L$ là đầy đủ. Sắp tốt một tập con $S$ thành $\{s_\xi : \xi < \alpha\}$ (@thm:cho-well-ordering), và chứng minh bằng quy nạp siêu hạn (@thm:tfr-induction) rằng mỗi tập $\{s_\eta : \eta < \xi\}$ có một hội.
2. Bây giờ cho $L$ là một dàn không đầy đủ, và lấy một xích được sắp tốt $W$ không có hội. Cho $U$ là tập các cận trên của $W$. Chứng minh rằng $U$ là một tập trên, rằng $a \wedge b \in U$ với $a, b \in U$, và rằng $U$ không có phần tử nhỏ nhất.
3. Gọi một xích $V \subseteq U$ là sắp tốt đối ngẫu khi mỗi tập con khác rỗng của $V$ có một phần tử lớn nhất. Dùng bổ đề Zorn (@thm:cho-zorn) để tìm một xích sắp tốt đối ngẫu $V \subseteq U$ sao cho không có $u \in U$ nào nằm dưới mọi phần tử của $V$.
4. Với $x \notin U$, cho $f(x)$ là phần tử $w \in W$ nhỏ nhất với $w \not\le x$. Với $x \in U$, cho $f(x)$ là phần tử $v \in V$ lớn nhất với $x \not\le v$. Chứng minh rằng $f$ được định nghĩa tốt và bảo toàn thứ tự, và rằng nó không có điểm bất động.
5. Kết luận rằng một dàn là đầy đủ khi và chỉ khi mỗi ánh xạ bảo toàn thứ tự từ nó vào chính nó có một điểm bất động.
:::

::: exercise exr:ltc-lean-lfp {level=2 lean=true}
Trong Lean, phát biểu và chứng minh tính chất điểm bất động nhỏ nhất của @thm:ltc-knaster-tarski cho `OrderHom.lfp` của Mathlib: nó là một điểm bất động, và nó nằm dưới mỗi $a$ với $f(a) \le a$. Dùng `OrderHom.isFixedPt_lfp` và `OrderHom.lfp_le`.

```lean
example {α : Type*} [CompleteLattice α] (f : α →o α) :
    f (OrderHom.lfp f) = OrderHom.lfp f ∧ ∀ a, f a ≤ a → OrderHom.lfp f ≤ a := by
  sorry
```
:::

## Cùng trao đổi

- Trong ba trong số bốn họ của @sec:ltc-opening, hội của hai thành viên thường không là hợp của chúng. Giải thích cho một người bạn vì sao phép hợp không dùng được trong ba họ này, và hội là gì thay vào đó. Vì sao nó vẫn dùng được với hai tập đóng?
- Chứng minh của @thm:ltc-knaster-tarski lấy giao của một tập chứa chính điểm bất động mà nó tìm. Một số người đọc thấy điều này là lập luận vòng quanh. Có đúng vậy không? So sánh với chứng minh bằng phép lặp của @eq:ltc-kleene.
- Một toán tử bao đóng được xác định bởi các tập đóng của nó, và một phép đối cực được xác định bởi quan hệ của nó. Những toán tử bao đóng nào mà bạn biết đến từ một phép đối cực? Thử với toán tử nhóm con và bao đóng tôpô.
- *Dạy lại cho người khác.* Giải thích trên bảng đen vì sao các điểm bất động của ánh xạ trong @ex:ltc-not-sublattice tạo thành một dàn đầy đủ không là dàn con. Đề nghị người nghe tìm một ánh xạ khác trên cùng dàn đó có cùng tính chất.
- Dự án: Đếm các hệ tập đóng trên một tập có bốn phần tử bằng một chương trình, và đếm lại chúng sai khác một hoán vị của bốn điểm. So sánh các dàn các tập đóng mà bạn tìm được với các dàn của Chương 2.
