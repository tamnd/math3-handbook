---
title: "Bài tập"
source: content/G27-dimension-and-continua/01-peano-curves/exercises.md
source_hash: "eb0db70b"
translator: agent
reviewed_by: ""
---

::: exercise exr:pean-hilbert-symmetry {level=1}
Cho $R(x, y) = (1 - x, y)$, phép đối xứng của $I^2$ qua đường thẳng $x = \tfrac12$. Chỉ ra rằng $R \circ w_i \circ R = w_{3-i}$ với $i = 0, 1, 2, 3$, và dùng tính duy nhất trong @def:pean-hilbert-curve để chứng minh rằng $H(1 - t) = R(H(t))$ với mọi $t \in I$. Kiểm tra đẳng thức tại $t = \tfrac{1}{12}$, nơi $H(\tfrac{1}{12}) = (\tfrac12, 0)$.
:::

::: exercise exr:pean-centre-polygon {level=1}
Cho $c_0, \dots, c_{4^n - 1}$ là tâm của các ô của các từ có độ dài $n$, theo thứ tự của các từ. Cho $\gamma_n \colon I \to I^2$ là đường đi bằng $c_0$ trên $[0, \tfrac12 4^{-n}]$, bằng $c_{4^n - 1}$ trên $[1 - \tfrac12 4^{-n}, 1]$, nhận giá trị $c_k$ tại thời điểm $(k + \tfrac12) 4^{-n}$, và tuyến tính giữa các thời điểm này. Chỉ ra rằng $\lvert \gamma_n(t) - H(t) \rvert \le \sqrt{2} \cdot 2^{-n}$ với mọi $t$. Vậy các đường gấp khúc của @fig:pean-hilbert hội tụ đều về $H$.
:::

::: exercise exr:pean-harmonic-comb {level=1}
Cái lược là hợp $K \subseteq \mathbb{R}^2$ của đoạn thẳng $I \times \{ 0 \}$, đoạn thẳng $\{ 0 \} \times I$, và các đoạn thẳng $\{ \tfrac1n \} \times I$ với $n \ge 1$. Chỉ ra rằng $K$ là một continuum liên thông đường, rằng nó không liên thông địa phương tại các điểm $(0, y)$ với $y > 0$, và rằng nó không phải là một ảnh liên tục của $I$.
:::

::: exercise exr:pean-warsaw-circle {level=2}
Cho $G = \{ (x, \sin(1/x)) : 0 < x \le 1/\pi \}$, cho $J = \{ 0 \} \times [-1, 1]$, và cho $A$ là cung gấp khúc đi qua $(0, -1)$, $(0, -2)$, $(1/\pi, -2)$ và $(1/\pi, 0)$. Hợp $W = G \cup J \cup A$ là đường tròn Warsaw. Chỉ ra rằng $W$ là một continuum, rằng nó liên thông cung, và rằng nó không liên thông địa phương. Vậy mệnh đề đảo của @thm:pean-arcwise sai.
:::

::: exercise exr:pean-peano-holder {level=2}
Cho $\gamma \colon I \to I^2$ là một ánh xạ có hai tính chất với mỗi $n \ge 0$. Nó ánh xạ mỗi đoạn $[k 9^{-n}, (k + 1) 9^{-n}]$ vào một hình vuông cạnh $3^{-n}$, và các hình vuông của hai đoạn liên tiếp có chung một cạnh. Chỉ ra rằng $\lvert \gamma(s) - \gamma(t) \rvert \le 3 \sqrt{5} \, \lvert s - t \rvert^{1/2}$. Đường cong Peano của Mục 1.1 có hai tính chất này, như @fig:pean-opening cho thấy với $n \le 3$.
:::

::: exercise exr:pean-no-injection {level=2}
1. Chỉ ra rằng không có đơn ánh liên tục $I^2 \to \mathbb{R}$.
2. Cho $n \ge 2$. Chỉ ra rằng không có đường cong lấp đầy $\gamma \colon I \to \mathbb{R}^n$ nào là đơn ánh. Hãy dùng một quả cầu mở $B \subseteq \gamma(I)$ và tập $\gamma^{-1}(B)$.
:::

::: exercise exr:pean-polygonal-arcs {level=2}
Cho $U \subseteq \mathbb{R}^n$ là tập mở liên thông, và cho $x \ne y$ trong $U$.

1. Suy ra từ @thm:pean-arcwise rằng $x$ và $y$ là các điểm đầu mút của một cung tôpô trong $U$. Hãy áp dụng định lý trong một khối lập phương đóng lớn.
2. Chỉ ra trực tiếp rằng $x$ và $y$ được nối bởi một đường đi gấp khúc trong $U$. Rồi chỉ ra rằng một đường đi như vậy với số đoạn thẳng ít nhất là một cung tôpô.
:::

::: exercise exr:pean-ah-padding {level=2}
Trong chứng minh của @thm:pean-alexandroff-hausdorff, lặp lại một số con của mỗi nút, sao cho một nút $v$ có đúng $2^{j(v)}$ con với một $j(v) \ge 1$ nào đó. Mã hóa các con của $v$ bằng $2^{j(v)}$ từ có độ dài $j(v)$ với các chữ số $0$ và $2$. Chỉ ra rằng khi đó mọi điểm của $C$ là mã của một đường đi, nên $K = C$ và chứng minh không cần phép co rút.
:::

::: exercise exr:pean-three-sets {level=2}
1. Cho $A_0, A_1, A_2$ là các tập đóng phủ $\Delta^2$, sao cho $A_i$ không gặp mặt tối đa $F_i$ với mỗi $i$. Chỉ ra rằng $A_0 \cap A_1 \cap A_2 \ne \varnothing$.
2. Hãy cho ba tập đóng phủ $\Delta^2$, sao cho $e_i \in A_i$ với mỗi $i$ và giao của chúng rỗng. Điều kiện nào của phần 1 không thỏa?
:::

::: exercise exr:pean-brouwer-sperner {level=2}
Chứng minh @cor:pean-brouwer cho $\Delta^n$ từ @thm:pean-sperner, không dùng @lem:pean-kkm. Cho $f \colon \Delta^n \to \Delta^n$ liên tục, và gán cho mỗi đỉnh $v$ của một phép tam giác phân mịn một nhãn $i \in \chi(v)$ sao cho $f(v)_i \le v_i$. Chỉ ra rằng có một $i$ như vậy, rồi cho các phép tam giác phân mịn dần.
:::

::: exercise exr:pean-earring {level=2}
Với $n \ge 1$, cho $E_n$ là đường tròn bán kính $\tfrac1n$ với tâm $(\tfrac1n, 0)$, và cho $E = \bigcup_{n \ge 1} E_n$, bông tai Hawaii.

1. Chỉ ra rằng $E$ là một continuum Peano.
2. Viết ra một ánh xạ liên tục từ $I$ lên $E$, không dùng @thm:pean-hahn-mazurkiewicz.
:::

::: exercise exr:pean-hilbert-compute {level=2 compute=true}
Dùng `HilbertCell` và `HilbertIndex` của examples/G27/curves để liệt kê các ô của đường cong Hilbert với $n = 3$. Kiểm tra rằng hai hàm này là ngược của nhau trên lưới cạnh $2^{-6}$. Rồi dùng `HilbertValue` để tìm giá trị lớn nhất của $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$ trên các thời điểm $s \ne t$ trong $\{ k / 4^5 \}$, và so sánh nó với hằng số của @prop:pean-hilbert-onto. Dùng `PeanoCell` để liệt kê các hình vuông của đường cong Peano với $n = 1$.
:::

::: exercise exr:pean-cube-not-holder {level=3}
Chỉ ra rằng không có ánh xạ $\gamma \colon I \to Q$ lên khối lập phương Hilbert nào thỏa $d(\gamma(s), \gamma(t)) \le M \lvert s - t \rvert^{\alpha}$ với các hằng số $M$ và $\alpha > 0$. Hãy dùng các điểm của $Q$ có $k$ tọa độ đầu nằm trong $\{ 0, 2^{-k}, 2 \cdot 2^{-k}, \dots, 1 \}$ và các tọa độ còn lại bằng $0$. So sánh với @cor:pean-images-of-interval.
:::

::: exercise exr:pean-dendrite {level=3}
Một đenđrit (dendrite) là một continuum Peano không chứa đường cong đóng đơn nào, tức là không chứa tập con nào đồng phôi với một đường tròn. Chỉ ra rằng trong một đenđrit, hai điểm phân biệt là các điểm đầu mút của đúng một cung tôpô.
:::

::: exercise exr:pean-four-values {level=3}
1. Chỉ ra rằng $H$ nhận giá trị $(\tfrac12, \tfrac14)$ tại bốn thời điểm $\tfrac{5}{48}$, $\tfrac{7}{48}$, $\tfrac{41}{48}$ và $\tfrac{43}{48}$. Hãy dùng khai triển của chúng trong cơ số $4$.
2. Chỉ ra rằng $H$ không nhận giá trị nào tại quá bốn thời điểm.
:::

::: exercise exr:pean-binary-lean {level=2 lean=true}
Định nghĩa ánh xạ nhị phân trên không gian `ℕ → Bool` của các dãy nhị phân. Nó là tổng của các số hạng $2^{-n-1}$ trên các vị trí $n$ có chữ số `true`. Chứng minh trong Lean rằng nó liên tục.

```lean
import Mathlib

noncomputable def binaryMap (b : ℕ → Bool) : ℝ :=
  ∑' n, (if b n then (1 / 2 : ℝ) ^ (n + 1) else 0)

theorem continuous_binaryMap : Continuous binaryMap := by
  sorry
```

Mỗi số hạng liên tục, vì `ℕ → Bool` có tôpô tích và `Bool` rời rạc. Khi đó bổ đề `continuous_tsum` cần một cận của các số hạng bởi một dãy khả tổng, chẳng hạn `summable_geometric_two`.
:::

## Cùng trao đổi

- Song ánh Cantor từ $I$ lên $I^2$ và đường cong Hilbert đều nối một đoạn thẳng với một hình vuông. Hãy giải thích cho một người bạn mỗi ánh xạ giữ lại điều gì và mất điều gì, và vì sao không ánh xạ nào giữ được cả hai.
- Chứng minh của @thm:pean-hahn-mazurkiewicz dùng ba công cụ: một ánh xạ từ tập Cantor, các cung nhỏ, và một cách chọn một cung cho mỗi khe hở. Công cụ nào cần tính liên thông địa phương, và công cụ nào chỉ cần tính compact?
- Bổ đề Sperner đếm các nhãn, còn định lý Brouwer nói về các ánh xạ. Bước nào của chứng minh của @lem:pean-kkm biến một phép đếm hữu hạn thành một khẳng định về các tập đóng?
- *Dạy lại cho người khác.* Vẽ hai đường gấp khúc đầu tiên của đường cong Hilbert trên bảng, và dùng @eq:pean-self-similar để giải thích vì sao đường cong nhận giá trị $(\tfrac12, \tfrac12)$ ba lần. Rồi dùng lưới để chỉ ra vì sao không giá trị nào được nhận năm lần.
- Dự án: Viết một chương trình vẽ đường gấp khúc thứ $n$ của đường cong Peano từ công thức ở Mục 1.1, và so sánh thứ tự các hình vuông của nó với thứ tự của đường cong Hilbert. Rồi vẽ các đường gấp khúc của đường cong Lebesgue và giải thích vì sao đường cong đó khả vi tại mỗi điểm nằm ngoài tập Cantor.
