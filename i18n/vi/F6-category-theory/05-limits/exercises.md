---
title: Bài tập
source: content/F6-category-theory/05-limits/exercises.md
source_hash: "c0526e68"
translator: agent
reviewed_by: ""
---

::: exercise exr:lim-grp-terminal {level=1}
Chứng minh rằng nhóm tầm thường vừa là một vật đầu vừa là một vật cuối của $\mathsf{Grp}$. Tìm các vật đầu và các vật cuối của $\mathsf{Ring}$, và chứng minh rằng chúng không đẳng cấu.
:::

::: exercise exr:lim-poset-product {level=1}
Cho $P$ và $Q$ là các tập sắp thứ tự bộ phận. Sắp thứ tự $P \times Q$ bằng cách đặt $(p, q) \le (p', q')$ khi $p \le p'$ và $q \le q'$. Chứng minh rằng $P \times Q$ cùng với hai phép chiếu là một tích của $P$ và $Q$ trong $\mathsf{Pos}$. Nó có phải là một thứ tự toàn phần khi $P$ và $Q$ là các thứ tự toàn phần không?
:::

::: exercise exr:lim-z-equalizer {level=1}
Cho $f, g \colon \mathbb{Z} \to \mathbb{Z}$ là các đồng cấu $f(n) = 4n$ và $g(n) = 10n$. Tìm bộ cân bằng và bộ đối cân bằng của chúng trong $\mathsf{Ab}$. Chứng minh rằng bộ cân bằng của hai đồng cấu $\mathbb{Z} \to \mathbb{Z}$ luôn là $\{0\}$ hoặc $\mathbb{Z}$.
:::

::: exercise exr:lim-sets-two-three {level=1}
Cho $X$ có $2$ phần tử và $Y$ có $3$ phần tử. Viết ra một đối tích và một tích của $X$ và $Y$ trong $\mathsf{Set}$. Với một tập $Z$ có $4$ phần tử, đếm các ánh xạ $X \sqcup Y \to Z$ và các cặp ánh xạ $X \to Z$, $Y \to Z$, và giải thích vì sao hai số này bằng nhau.
:::

::: exercise exr:lim-mono-kernel-pair {level=2}
Cho $f \colon X \to Y$ là một cấu xạ. Chứng minh rằng $f$ là một đơn cấu khi và chỉ khi hình vuông có $1_X$, $1_X$ ở hai cạnh và $f$, $f$ ở hai cạnh còn lại là một hình vuông tích thớ. Trong $\mathsf{Set}$, hãy mô tả tích thớ của $f$ dọc theo chính nó khi $f$ không đơn ánh.
:::

::: exercise exr:lim-cring-coproduct {level=2}
Cho $A$ và $B$ là các vành giao hoán. Hãy phác thảo chứng minh rằng $A \otimes_{\mathbb{Z}} B$, với phép nhân $(a \otimes b)(a' \otimes b') = a a' \otimes b b'$ và các ánh xạ $a \mapsto a \otimes 1$ và $b \mapsto 1 \otimes b$, là một đối tích của $A$ và $B$ trong $\mathsf{CRing}$. Tìm đối tích của $\mathbb{Z}[x]$ và $\mathbb{Z}[y]$, và đối tích của $\mathbb{Z}/2$ và $\mathbb{Z}/3$.
:::

::: exercise exr:lim-divisibility-lattice {level=2}
Sắp thứ tự $\mathbb{N} = \{0, 1, 2, \dots\}$ theo quan hệ chia hết. Chứng minh rằng tập sắp thứ tự bộ phận này là một dàn đầy đủ. Tìm tích và đối tích của họ gồm mọi số nguyên tố, và tích và đối tích của họ rỗng.
:::

::: exercise exr:lim-grp-coproduct {level=2}
Cho $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên, và cho $\iota_1, \iota_2 \colon \mathbb{Z} \to \mathbb{Z} \ast \mathbb{Z}$ là các phép nhúng của một đối tích. Chứng minh rằng ánh xạ $U(\mathbb{Z}) \sqcup U(\mathbb{Z}) \to U(\mathbb{Z} \ast \mathbb{Z})$ cho bởi $U(\iota_1)$ và $U(\iota_2)$ không đơn ánh và cũng không toàn ánh. Vậy $U$ không bảo toàn đối tích của hai vật.
:::

::: exercise exr:lim-wedge-pushout {level=2}
Cho $X$ và $Y$ là các không gian với các điểm $x_0$ và $y_0$. Chứng minh rằng tổng nêm $X \vee Y$, với tôpô thương từ $X \sqcup Y$, là một đối tích thớ trong $\mathsf{Top}$ của các ánh xạ $\{\ast\} \to X$ và $\{\ast\} \to Y$ có ảnh là $x_0$ và $y_0$. Hãy dùng các tính chất phổ dụng của hợp rời và của không gian thương.
:::

::: exercise exr:lim-colimits-construction {level=3}
Chứng minh mệnh đề đối ngẫu của @thm:lim-products-equalizers: một phạm trù có mọi đối tích của các họ đánh chỉ số bởi tập và mọi bộ đối cân bằng là đối đầy đủ. Viết ra hai cấu xạ $\coprod_{u \colon i \to j} D(i) \to \coprod_i D(i)$ và kiểm tra tính chất phổ dụng của bộ đối cân bằng của chúng. Với $\mathsf{Set}$, so sánh kết quả với @prop:lim-set.
:::

::: exercise exr:lim-hom-colimits {level=3}
Cho $\mathcal{C}$ là phạm trù nhỏ địa phương, cho $X$ là một vật, và cho $(S, s)$ là một đối giới hạn của một biểu đồ $D \colon J \to \mathcal{C}$. Chứng minh rằng ánh xạ $h \mapsto (h \circ s_i)_i$ là một song ánh từ $\operatorname{Hom}(S, X)$ đến $\lim_i \operatorname{Hom}(D(i), X)$. Suy ra rằng $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ gửi đối giới hạn trong $\mathcal{C}$ đến giới hạn trong $\mathsf{Set}$. Điều này nói gì cho một bộ đối cân bằng của các nhóm?
:::

::: exercise exr:lim-pushout-pasting {level=3}
Phát biểu và chứng minh bổ đề dán cho đối tích thớ, tức mệnh đề đối ngẫu của @prop:lim-pasting. Cho $A \to B$, $A \to C$ và $C \to E$ là các ánh xạ giữa các không gian. Hãy dùng bổ đề để chứng minh rằng việc dán $B$ vào $C$ dọc theo $A$, rồi dán kết quả vào $E$ dọc theo $C$, cho cùng một không gian như việc dán $B$ vào $E$ dọc theo $A$.
:::

::: exercise exr:lim-filtered-groups {level=3}
Cho $J$ nhỏ và lọc, và cho $D \colon J \to \mathsf{Grp}$ là một biểu đồ. Cho $S$ là đối giới hạn của các tập nền, như trong @prop:lim-filtered-set.

1. Chứng minh rằng $[i, x] \cdot [j, y] = [k, D(u)(x) \, D(v)(y)]$, với $u \colon i \to k$ và $v \colon j \to k$ bất kỳ, là một luật nhóm được xác định tốt trên $S$.
2. Chứng minh rằng $S$ với luật này là một đối giới hạn của $D$ trong $\mathsf{Grp}$, và rằng hàm tử quên tạo đối giới hạn lọc.
3. Dùng phần 2 để chứng minh rằng hợp của một xích các nhóm abel là abel. Hãy cho một ví dụ cho thấy hợp của một xích các nhóm hữu hạn không nhất thiết hữu hạn.
:::

::: exercise exr:lim-fields-square {level=3}
Cho $\mathbb{F}_4$ là trường có $4$ phần tử. Chứng minh rằng trong phạm trù các trường không có tích của $\mathbb{F}_4$ với chính nó. Đếm các đồng cấu $\mathbb{F}_4 \to \mathbb{F}_4$, và so sánh các đồng cấu từ $\mathbb{F}_4$ đến một tích với các cặp đồng cấu vào hai nhân tử. Vì sao lập luận của @prop:lim-fields không dùng được ở đây?
:::

::: exercise exr:lim-kan {level=4 source=kan1958}
Kan mô tả giới hạn qua hàm tử đường chéo $\Delta \colon \mathcal{C} \to [J, \mathcal{C}]$, hàm tử gửi $T$ đến hàm tử hằng $\Delta T$.

1. Chứng minh rằng $\Delta$ là một hàm tử, và rằng các nón trên $D$ với đỉnh $T$ chính là các phép biến đổi tự nhiên $\Delta T \Rightarrow D$.
2. Giả sử mỗi biểu đồ $D$ có hình dạng $J$ đều có một giới hạn. Chứng minh rằng $D \mapsto \lim D$ mở rộng thành một hàm tử $[J, \mathcal{C}] \to \mathcal{C}$, và rằng song ánh $\operatorname{Hom}(T, \lim D) \cong \operatorname{Hom}(\Delta T, D)$ tự nhiên theo $T$ và theo $D$.
3. Mô tả hàm tử của phần 2 khi $J$ là phạm trù rời rạc có hai vật, và khi $J$ là cặp song song, với $\mathcal{C} = \mathsf{Set}$.

Chương 6 gọi song ánh này là một phép liên hợp: hàm tử giới hạn là liên hợp phải của $\Delta$.
:::

::: exercise exr:lim-compactly-generated {level=4 source=riehl2016}
Gọi một không gian $X$ là sinh compact khi một tập con $A \subseteq X$ đóng khi và chỉ khi $u^{-1}(A)$ đóng với mọi ánh xạ liên tục $u \colon K \to X$ từ một không gian Hausdorff compact $K$. Cho $\mathsf{CG}$ là phạm trù con đầy của $\mathsf{Top}$ gồm các không gian này. Hãy làm các bước sau ở mức phác thảo:

1. Chứng minh rằng một đối giới hạn trong $\mathsf{Top}$ của một biểu đồ gồm các không gian sinh compact là sinh compact, nên $\mathsf{CG}$ đối đầy đủ, với các đối giới hạn của $\mathsf{Top}$.
2. Với một không gian $X$, cho $kX$ là tập $X$ với các tập đóng là các $A$ sao cho mọi $u^{-1}(A)$ đều đóng. Chứng minh rằng $kX$ sinh compact, rằng ánh xạ đồng nhất $kX \to X$ liên tục, và rằng mọi ánh xạ liên tục từ một không gian sinh compact vào $X$ cũng liên tục khi xem như ánh xạ vào $kX$.
3. Suy ra rằng $\mathsf{CG}$ đầy đủ, với giới hạn của $D$ bằng $k$ áp dụng cho giới hạn của $D$ trong $\mathsf{Top}$.
:::

::: exercise exr:lim-coeq-compute {level=2 compute=true}
Cho $f, g \colon \{0, \dots, 4\} \to \{0, \dots, 7\}$ được cho bởi các bảng $f = (0, 1, 2, 3, 4)$ và $g = (1, 2, 0, 5, 6)$.

1. Tìm bộ đối cân bằng của $f$ và $g$ bằng tay: liệt kê các lớp. Chạy `Coequalizer(8, f, g)` và so sánh, như phép thử `TestCoequalizerFiveToEight` làm.
2. Cho $A = \{0, 1\}$, $B = \{0\}$ và $C = \{0, 1, 2\}$, với $f = (0, 0)$ và $g = (0, 2)$. Tìm đối tích thớ của $f$ và $g$ bằng tay, và so sánh với `Pushout(1, 3, f, g)`.
3. Thay đổi $g$ trong phần 1 sao cho bộ đối cân bằng có đúng $3$ lớp, và kiểm tra bằng chương trình.
:::

::: exercise exr:lim-lean-terminal {level=2 lean=true}
Trong Mathlib, `IsTerminal T` nói rằng `T` là một vật cuối. Với `hT : IsTerminal T`, cấu xạ `hT.from X : X ⟶ T` là cấu xạ đến `T`, và `hT.hom_ext f g` chứng minh rằng hai cấu xạ `f g : X ⟶ T` bằng nhau. Hãy chứng minh @prop:lim-terminal-unique cho các vật cuối, bằng hai tên này:

```lean
import Mathlib.CategoryTheory.Limits.Shapes.IsTerminal
open CategoryTheory Limits

example {C : Type*} [Category C] {T T' : C} (hT : IsTerminal T) (hT' : IsTerminal T') : T ≅ T' where
  hom := sorry
  inv := sorry
  hom_inv_id := sorry
  inv_hom_id := sorry
```

Sau đó tìm chứng minh một dòng bằng `IsTerminal.uniqueUpToIso`.
:::

::: lean exr:lim-lean-terminal
:::

## Cùng trao đổi

- Tích của các nhóm, của các vành và của các không gian đã được định nghĩa ba lần trong các tập trước. Hãy giải thích cho một người bạn @def:lim-product bổ sung điều gì, và điều gì nó không cho ta biết: nó không nói rằng một tích tồn tại, hay các phần tử của tích là gì.
- Hạt nhân của một đồng cấu là một bộ cân bằng, và một nhóm thương là một bộ đối cân bằng. Những phép dựng nào khác của A3 và G1 là giới hạn hoặc đối giới hạn, và với những hình dạng nào?
- Vì sao phạm trù các trường có rất ít giới hạn, trong khi phạm trù các vành giao hoán có tất cả? Hãy thảo luận xem một trường không làm được điều gì mà một vành làm được.
- Hàm tử quên $\mathsf{Top} \to \mathsf{Set}$ bảo toàn mọi giới hạn và đối giới hạn nhưng không tạo giới hạn nào. Hãy thảo luận xem điều này nói gì về mức độ một không gian được xác định bởi tập các điểm của nó.
- Một dự án nhỏ: với gói `finlim`, hãy tìm một biểu đồ gồm các tập hữu hạn trên cặp song song có giới hạn và đối giới hạn đều có một phần tử. Sau đó tìm một biểu đồ có giới hạn rỗng và đối giới hạn có một phần tử.
