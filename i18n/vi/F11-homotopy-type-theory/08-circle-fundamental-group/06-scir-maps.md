---
title: "Các ánh xạ của đường tròn"
source: content/F11-homotopy-type-theory/08-circle-fundamental-group/06-scir-maps.md
source_hash: "e28cb142"
translator: agent
reviewed_by: ""
---

Trong tôpô, một ánh xạ $S^1 \to S^1$ có một bậc, và hai ánh xạ đồng luân khi và chỉ khi bậc của chúng bằng nhau (@prop:fgrp-circle-classes). Trong lý thuyết kiểu, ta có thể mô tả toàn bộ kiểu $S^1 \to S^1$, không chỉ các lớp của nó. Theo @thm:hits-circle-universal, một ánh xạ là một điểm $x$ cùng với một vòng tại $x$. Vậy ta cần các vòng tại mọi điểm $x : S^1$, không chỉ tại $\mathrm{base}$.

## Các vòng tại mọi điểm

::: pitfall pit:scir-conjugation (Không thể chọn một đường tới base)
Để chuyển một vòng tại $x$ thành một vòng tại $\mathrm{base}$, ta có thể liên hợp nó với một đường $\mathrm{base} = x$. Nhưng không có họ đường $\prod_{x : S^1} (\mathrm{base} = x)$ nào, vì một họ như vậy sẽ làm cho $S^1$ co rút được, trái với @prop:hits-loop-nontrivial. Với mỗi $x$ riêng lẻ, đường tới $\mathrm{base}$ chỉ tồn tại thuần túy, theo @ex:trnc-circle-truncations và @thm:trnc-paths. Điều cứu ta là các vòng tại $\mathrm{base}$ giao hoán với nhau. Vì vậy kết quả của phép liên hợp không phụ thuộc vào đường đã chọn, và đây chính là điều phải kiểm tra ở phía trên $\mathrm{loop}$ trong chứng minh tiếp theo.
:::

::: lemma lem:scir-loops-everywhere (Các vòng tại mỗi điểm) {lean="none: Lean has no higher inductive types, and its Eq is a Prop with proof irrelevance, so a path constructor has no content there"}
Có $\varphi : \prod_{x : S^1} \bigl((x = x) \to \mathbb{Z}\bigr)$ với $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$, và mỗi $\varphi_x$ là một tương đương. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Đặt $P(x) := (x = x)$ và $R(x) := P(x) \to \mathbb{Z}$. Để quy nạp trên đường tròn vào $R$, ta lấy $\mathrm{wind}$ tại $\mathrm{base}$, và ta cần một đường $\mathrm{wind} =^R_{\mathrm{loop}} \mathrm{wind}$. Theo phần 1 của @lem:hits-over-functions với kiểu hằng $\mathbb{Z}$, chỉ cần đưa ra một đường $\mathrm{wind}(u) = \mathrm{wind}(\mathrm{transport}^P(\mathrm{loop}, u))$ với mỗi $u : \mathrm{base} = \mathrm{base}$.

Phần 4 của @thm:pths-transport-paths cho $\mathrm{transport}^P(\mathrm{loop}, u) = \mathrm{loop}^{-1} \bullet u \bullet \mathrm{loop}$. Đặt $w := \mathrm{wind}(u)$. Khi đó $u = \mathrm{loop}^w$ theo phần 1 của @prop:scir-winding, và phần 3 của @lem:scir-powers cho
$$ \mathrm{loop}^{-1} \bullet \mathrm{loop}^w \bullet \mathrm{loop} = \mathrm{loop}^{-1} \bullet \mathrm{loop} \bullet \mathrm{loop}^w = \mathrm{loop}^w . $$
Áp dụng $\mathrm{wind}$ cho đường hợp thành từ $\mathrm{transport}^P(\mathrm{loop}, u)$ tới $\mathrm{loop}^w$. Kết quả kết thúc ở $\mathrm{wind}(\mathrm{loop}^w) = w \equiv \mathrm{wind}(u)$, theo phần 1 của @prop:scir-winding. Nghịch đảo của nó là đường ta cần. Quy nạp trên đường tròn cho $\varphi$ với $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$.

Với mỗi $x$, kiểu các chứng minh rằng $\varphi_x$ là một tương đương là một mệnh đề theo @thm:uafe-equivalence-property. Tại $\mathrm{base}$, ánh xạ $\varphi_{\mathrm{base}} \equiv \mathrm{wind}$ là một tương đương theo @thm:scir-loops. @lem:scir-prop-induction cho khẳng định với mỗi $x$.
:::

## Kiểu các ánh xạ

::: theorem thm:scir-self-maps (Các ánh xạ từ đường tròn tới chính nó) {lean="none: Lean has no higher inductive types; the classical classes of maps are in prop:fgrp-circle-classes of Volume G5"}
Với $f : S^1 \to S^1$, đặt $\deg(f) := \varphi_{f(\mathrm{base})}(\mathrm{ap}_f(\mathrm{loop})) : \mathbb{Z}$, bậc của $f$. Ánh xạ $f \mapsto (f(\mathrm{base}), \deg(f))$ là một tương đương
$$ (S^1 \to S^1) \simeq S^1 \times \mathbb{Z} . $$
Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$ và tính ngoại diên của hàm.
:::

::: proof
Theo phần 2 của @thm:hits-circle-universal, $f \mapsto (f(\mathrm{base}), \mathrm{ap}_f(\mathrm{loop}))$ là một tương đương $(S^1 \to S^1) \simeq \sum_{x : S^1} (x = x)$. Theo @lem:scir-loops-everywhere, mỗi $\varphi_x$ là một tương đương. Vậy phần 1 của @thm:eqvt-total làm cho $(x, u) \mapsto (x, \varphi_x(u))$ thành một tương đương $\sum_{x : S^1} (x = x) \simeq \sum_{x : S^1} \mathbb{Z} \equiv S^1 \times \mathbb{Z}$. Hợp thành của hai tương đương đưa $f$ tới $(f(\mathrm{base}), \varphi_{f(\mathrm{base})}(\mathrm{ap}_f(\mathrm{loop})))$, tức là $(f(\mathrm{base}), \deg(f))$.
:::

::: example ex:scir-degrees (Một vài bậc)
Với $n : \mathbb{Z}$, đặt $m_n := \mathrm{rec}_{S^1}(\mathrm{base}, \mathrm{loop}^n)$. Khi đó $m_n(\mathrm{base}) \equiv \mathrm{base}$, nên $\deg(m_n) \equiv \mathrm{wind}(\mathrm{ap}_{m_n}(\mathrm{loop}))$. Đường $\beta'_{S^1}$ và phần 1 của @prop:scir-winding cho $\deg(m_n) = \mathrm{wind}(\mathrm{loop}^n) = n$. Vậy ánh xạ $m_n$ đi tới $(\mathrm{base}, n)$ qua tương đương của @thm:scir-self-maps.

Ánh xạ đồng nhất có bậc $1$, vì $\mathrm{ap}_{\mathrm{id}}(\mathrm{loop}) = \mathrm{loop}$ theo phần 4 của @prop:pths-ap-laws và $\mathrm{wind}(\mathrm{loop}) = \mathrm{pos}(0)$. Một ánh xạ hằng $\lambda x.\, \mathrm{base}$ có bậc $0$, vì $\mathrm{ap}$ của một ánh xạ hằng trên một đường $p$ là $\mathrm{refl}$, nhờ quy nạp theo $p$. Ánh xạ $m_2$ quay hai lần, và ánh xạ $m_{-1}$ quay một lần theo chiều ngược lại. @fig:scir-degree cho thấy các ánh xạ này.
:::

::: figure fig:scir-degree {fig=f11-scir-degree width=0.9}
Bốn ánh xạ của đường tròn, vẽ thành các vòng trong đường tròn đích. Ánh xạ hằng có bậc $0$, và ánh xạ đồng nhất có bậc $1$. Ánh xạ $m_2$ quấn hai lần và có bậc $2$. Ánh xạ $m_{-1}$ quấn một lần theo chiều ngược lại và có bậc $-1$.
:::

Tương đương của @thm:scir-self-maps giữ lại điểm $f(\mathrm{base})$. Với các lớp ánh xạ, ta quên điểm đó đi. Kết quả là dạng trong lý thuyết kiểu của @prop:fgrp-circle-classes.

::: corollary cor:scir-classes (Các lớp ánh xạ) {lean="none: Lean has no higher inductive types; the classical statement is prop:fgrp-circle-classes of Volume G5"}
Bậc cho một tương đương $\lVert S^1 \to S^1 \rVert_0 \simeq \mathbb{Z}$ đưa $\lvert m_n \rvert_0$ tới $n$. Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_0$ và $\mathcal{U}_1$, và tính ngoại diên của hàm.
:::

::: proof
Kiểu $\mathbb{Z}$ là một tập hợp, nên $\deg$ phân tích qua $\lVert S^1 \to S^1 \rVert_0$ theo @prop:trnc-universal. Gọi kết quả là $\overline{\deg}$. Ánh xạ $n \mapsto \lvert m_n \rvert_0$ đi theo chiều ngược lại, và $\overline{\deg}(\lvert m_n \rvert_0) = n$ theo @ex:scir-degrees. Còn phải chỉ ra $\lvert m_{\overline{\deg}(t)} \rvert_0 = t$ với mỗi $t$ trong phép chặt cụt. Đây là một đường trong một tập hợp, do đó là một mệnh đề, nên quy nạp trên phép chặt cụt đưa nó về $t \equiv \lvert f \rvert_0$.

Khẳng định $\lvert m_{\deg(f)} \rvert_0 = \lvert f \rvert_0$ là một mệnh đề, nên ta được phép dùng một đường $r : f(\mathrm{base}) = \mathrm{base}$ nếu đường đó tồn tại thuần túy. Nó tồn tại thuần túy theo @ex:trnc-circle-truncations và @thm:trnc-paths ở bậc $-1$. Qua tương đương của @thm:scir-self-maps, $f$ đi tới $(f(\mathrm{base}), \deg(f))$ và $m_{\deg(f)}$ đi tới $(\mathrm{base}, \deg(f))$. Đường $r$ cho một đường giữa hai cặp này trong $S^1 \times \mathbb{Z}$. Một tương đương phản xạ các đường theo @thm:eqvt-ap-equivalence, nên $f = m_{\deg(f)}$, và $\lvert \cdot \rvert_0$ của đường này là khẳng định.
:::

Cụm từ “tồn tại thuần túy” trong chứng minh là quan trọng. Một ánh xạ $f$ chỉ bằng $m_{\deg(f)}$ sau khi đã chọn một đường $f(\mathrm{base}) = \mathrm{base}$, và có vô số đường như vậy, nhiều như các phần tử của $\mathbb{Z}$. Phép chặt cụt quên đi sự lựa chọn đó.

::: check chk:scir-maps

1. Bậc của ánh xạ $m_3 \circ m_2$ là bao nhiêu? Hãy đoán trước, rồi dùng @exr:scir-degree-product.
2. Vì sao ta không thể định nghĩa $\varphi_x$ bằng phép liên hợp với một đường đã chọn từ $\mathrm{base}$ tới $x$?
3. Hai ánh xạ $f, g : S^1 \to S^1$ có $f(\mathrm{base}) \equiv g(\mathrm{base})$ và $\deg(f) = \deg(g)$. Chúng có bằng nhau không?
:::
