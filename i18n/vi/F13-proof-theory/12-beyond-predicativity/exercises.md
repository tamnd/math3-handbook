---
title: "Bài tập"
source: content/F13-proof-theory/12-beyond-predicativity/exercises.md
source_hash: "91dfd65c"
translator: agent
reviewed_by: ""
---

::: exercise exr:impd-three-five {level=1}
Gọi $I$ là tập nhỏ nhất gồm các số tự nhiên chứa 0 và, cùng với mỗi phần tử $n$, chứa cả $n + 3$ và $n + 5$. Hãy viết ra toán tử của nó. Những số nào không thuộc $I$? Giai đoạn của 15 là bao nhiêu?
:::

::: exercise exr:impd-positive {level=1}
Đưa các công thức sau về dạng chuẩn phủ định. Những công thức nào là dương? Những công thức nào cho một toán tử đơn điệu?

1. $\neg \exists y \, ( y < x \wedge \neg P(y) )$
2. $P(x) \rightarrow x = 0$
3. $x = 1 \vee ( P(x) \wedge \neg P(x) )$
:::

::: exercise exr:impd-small-values {level=1}
Tìm $\psi(\varepsilon_0)$, $\psi(\Omega \cdot 3)$, $\psi(\Omega^2 + 1)$ và $\psi(\Omega^2 + \Omega)$.
:::

::: exercise exr:impd-first-theory {level=1}
Sắp thứ tự các số thứ tự sau: $\psi(\Omega^{\omega})$, $\psi(\varepsilon_{\Omega + 1})$, $\omega^{\omega^2}$, $\psi(\Omega^{\Omega} \cdot 2)$, $\varphi_2(0)$. Với mỗi số, tìm hàng đầu tiên trong bảng của @sec:impd-table có số thứ tự lớn hơn nó.
:::

::: exercise exr:impd-intersection {level=2}
Cho $\Phi$ là một định nghĩa quy nạp trên $S$, và gọi $I$ là giao của mọi tập đóng. Không dùng số thứ tự, chỉ ra rằng $I$ đóng và $\Phi(I) = I$.
:::

::: exercise exr:impd-no-fixed-point {level=2}
Nêu một toán tử trên các tập số tự nhiên không đơn điệu và không có điểm bất động, cùng với một công thức cho nó. Đối với toán tử ấy, các tập $I^{\alpha}$ và $I^{< \alpha}$ của @eq:impd-stages là gì?
:::

::: exercise exr:impd-countable {level=2}
Cho $\Phi$ là một định nghĩa quy nạp trên các số tự nhiên. Chỉ ra rằng $I^{\alpha} = I^{< \alpha}$ với một số thứ tự đếm được $\alpha$ nào đó.
:::

::: exercise exr:impd-accessible {level=2}
Cho $\sqsubset$ là một quan hệ trên $S$.

1. Chỉ ra rằng $x$ thuộc phần đạt tới được khi và chỉ khi không có dãy vô hạn $x = x_0, x_1, x_2, \dots$ nào sao cho $x_{n + 1} \sqsubset x_n$ với mọi $n$.
2. Bây giờ giả sử $\sqsubset$ là một thứ tự tuyến tính. Chỉ ra rằng phần đạt tới được là một tập được sắp thứ tự tốt, và cùng với $x$ nó chứa mọi $y \sqsubset x$. Giai đoạn của $x$ là gì?
:::

::: exercise exr:impd-epsilon-values {level=2}
Chỉ ra rằng mỗi số epsilon $\eta \le \psi(\alpha)$ là một giá trị $\psi(\beta)$ với $\beta \le \alpha$. Những số thứ tự nào là giá trị của $\psi$?
:::

::: exercise exr:impd-psi-omega-plus {level=2}
Đặt $\kappa = \varphi_2(0)$. Chỉ ra rằng $\psi(\Omega + \alpha) = \varepsilon_{\kappa + \alpha}$ với mọi $\alpha \le \varphi_2(1)$.
:::

::: exercise exr:impd-without-condition {level=2}
Trong quy tắc 3 của @def:impd-psi, hãy bỏ điều kiện $\xi$ thuộc tập ấy. Khi đó $\psi'(\xi)$ thuộc $C'(\alpha)$ với mọi $\xi < \alpha$. Chỉ ra rằng $\psi'(\Omega) > \Omega$. Lập luận nào của @sec:impd-collapsing không còn đúng?
:::

::: exercise exr:impd-psi-multiples {level=3}
Chỉ ra rằng $\psi(\Omega \cdot (1 + \alpha)) = \varphi_2(\alpha)$ với mọi $\alpha \le \varphi_3(0)$. Điều gì xảy ra với những $\alpha$ lớn hơn nhưng vẫn dưới $\Omega$?
:::

::: exercise exr:impd-sums-alone {level=3}
Thay đổi @def:impd-psi như sau: đưa $0$, $1$ và $\Omega$ vào tập, và chỉ lấy các tổng, không lấy lũy thừa của $\omega$. Gọi hàm mới là $\chi$. Chỉ ra rằng $\chi(\alpha) = \omega^{1 + \alpha}$ với $\alpha < \varepsilon_0$, và $\chi(\Omega) = \varepsilon_0$. Giá trị $\chi(\Omega + 1)$ là bao nhiêu?
:::

::: exercise exr:impd-open-game {level=3}
Anna và Ben lần lượt đi, và mỗi vị trí có ít nhất một nước đi. Anna thắng ngay khi đạt tới một vị trí của một tập $G$ cho trước. Nếu điều này không bao giờ xảy ra thì Ben thắng. Hãy định nghĩa bằng một toán tử tập các vị trí mà từ đó Anna có thể buộc phần thắng về mình. Chỉ ra rằng từ mỗi vị trí, một trong hai người chơi có một chiến lược thắng.
:::

::: exercise exr:impd-consistency {level=3}
Chỉ ra rằng $\mathsf{ID}_1$ chứng minh $\mathrm{Con}_{\mathsf{PA}}$. Hãy dùng @thm:impd-lower, @lem:onot-ti-descent và @thm:gent-consistency. Những gì phải được hình thức hóa trong $\mathsf{ID}_1$?
:::

::: exercise exr:impd-gammas {level=3}
Gọi $\Gamma_{\alpha}$ là số thứ tự thứ $\alpha$ trong danh sách mọi $\eta$ với $\varphi_{\eta}(0) = \eta$, và gọi $\kappa$ là số thứ tự nhỏ nhất với $\Gamma_{\kappa} = \kappa$.

1. Vì sao $\alpha \mapsto \Gamma_{\alpha}$ là một hàm chuẩn tắc? Chỉ ra rằng $\alpha < \Gamma_{\alpha}$ với $\alpha < \kappa$.
2. Cho $1 \le \beta < \Omega$. Chỉ ra rằng $\Omega^{\Omega} \cdot \beta$ thuộc $D_{\zeta}$ khi và chỉ khi $\beta < \zeta$.
3. Chỉ ra rằng $\psi(\Omega^{\Omega} \cdot (1 + \alpha)) = \Gamma_{\alpha}$ với mọi $\alpha \le \kappa$. *Gợi ý.* Hãy dùng @lem:impd-step với $\gamma = \Omega$.
4. Cho $\nu < \Omega^{\Omega + 1}$ thuộc $D_{\kappa}$. Chỉ ra rằng $\psi(\nu) < \kappa$. Từ đó suy ra $\psi(\Omega^{\Omega + 1}) = \kappa$.
5. Giá trị $\psi(\Omega^{\Omega + 1} \cdot 2)$ là bao nhiêu?
:::

::: exercise exr:impd-list {level=2 compute=true}
Liệt kê bằng tay mọi ký hiệu số thứ tự có kích thước 3 và lớn hơn $\Omega$, theo đúng thứ tự của chúng. Kiểm tra danh sách bằng hàm `All` của gói `collapse`. Sau đó cho chương trình tìm, với mỗi kích thước đến 7, ký hiệu số thứ tự lớn nhất và ký hiệu số thứ tự lớn nhất dưới $\Omega$. Bạn thấy gì, và vì sao? Số $\Gamma_0$ có kích thước nào?
:::

::: exercise exr:impd-lean-least {level=2 lean=true}
Chỉ ra trong Lean rằng giao của mọi tập đóng của một toán tử đơn điệu là một điểm bất động, và nó có nguyên lý quy nạp @eq:impd-id-least.

```lean
example (Φ : Set ℕ → Set ℕ) (hΦ : Monotone Φ) :
    let I : Set ℕ := {n | ∀ X, Φ X ⊆ X → n ∈ X}
    Φ I = I ∧ ∀ F : Set ℕ, Φ F ⊆ F → I ⊆ F := by
  sorry
```
:::
