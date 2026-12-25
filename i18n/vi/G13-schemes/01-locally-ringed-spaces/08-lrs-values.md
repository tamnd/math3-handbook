---
title: "Các giá trị của một hàm"
source: content/G13-schemes/01-locally-ringed-spaces/08-lrs-values.md
source_hash: "e9aa2dc5"
translator: agent
reviewed_by: ""
---

## Nơi một hàm khả nghịch

Trong mục này, $f$ và $g$ là các hàm trên một không gian vành địa phương $X$, và $\varphi$ là một cấu xạ giữa các không gian. Các trường $\kappa(x)$ có thể khác nhau từ điểm này sang điểm khác, nên $f$ không phải là một ánh xạ đến cùng một trường. Nhưng câu hỏi liệu $f(x) = 0$ hay không thì có nghĩa tại mọi điểm.

::: proposition prop:lrs-invertible (Tập mà trên đó một hàm khả nghịch)
Cho $X$ là một không gian vành địa phương và $f \in \Gamma(X, \mathcal{O}_X)$. Đặt $X_f = \{ x \in X : f(x) \ne 0 \}$.

1. Ta có $x \in X_f$ khi và chỉ khi mầm $f_x$ là phần tử khả nghịch của $\mathcal{O}_{X,x}$.
2. Tập $X_f$ là mở, và $f|_{X_f}$ là phần tử khả nghịch của $\mathcal{O}_X(X_f)$. Một tập mở $U$ nằm trong $X_f$ khi và chỉ khi $f|_U$ là phần tử khả nghịch của $\mathcal{O}_X(U)$.
3. Ta có $X_{fg} = X_f \cap X_g$ với $f, g \in \Gamma(X, \mathcal{O}_X)$.
4. Với một cấu xạ $\varphi : Y \to X$ giữa các không gian vành địa phương, $\varphi^{-1}(X_f) = Y_{\varphi^\flat(f)}$.
:::

::: proof
1. Trong một vành địa phương, các phần tử nằm ngoài iđêan tối đại là các phần tử khả nghịch.
2. Cho $x \in X_f$. Có một tập mở $W$ quanh $x$ và $g \in \mathcal{O}_X(W)$ với $f_x g_x = 1$, và sau khi thu nhỏ $W$ ta có $f|_W \, g = 1$ trên $W$. Khi đó $f_y$ khả nghịch với mọi $y \in W$, nên $W \subseteq X_f$, và $X_f$ là mở. Nghịch đảo của $f$ trên một tập mở là duy nhất. Vậy các nghịch đảo trên các tập $W$ này dán thành một nghịch đảo của $f$ trên $X_f$. Nếu $U \subseteq X_f$ thì thu hẹp lên $U$ là khả nghịch. Nếu $f|_U$ khả nghịch thì mọi mầm của nó khả nghịch, và $U \subseteq X_f$.
3. Một tích trong $\kappa(x)$ khác không khi và chỉ khi cả hai thừa số khác không.
4. Theo @prop:lrs-vanish, $f(\varphi(y)) \ne 0$ khi và chỉ khi $\varphi^\flat(f)(y) \ne 0$.
:::

::: lean prop:lrs-invertible
:::

Vậy một hàm không có không điểm thì khả nghịch.

Nếu $f(x) \ne 0$ thì $f_x \ne 0$, nên $X_f \subseteq \operatorname{supp} f$. Hai tập này có thể khác nhau. Với hàm $\max(0, x)$ trên $\mathbb{R}$, tập $X_f$ là nửa đường thẳng mở $x > 0$, còn giá là nửa đường thẳng đóng $x \ge 0$. Hãy so sánh hai hàm trong @fig:lrs-value.

::: figure fig:lrs-value {fig=g13-lrs-value width=0.95}
Trái: một hàm liên tục $f$ trên một đường thẳng với ba không điểm, giá trị của nó tại hai điểm, và tập mở $X_f$ mà trên đó $1/f$ tồn tại. Các chấm rỗng không thuộc $X_f$. Phải: hàm $\varepsilon$ trên điểm kép. Giá trị của nó bằng $0$, nên $X_\varepsilon$ là rỗng, nhưng giá của nó là điểm đó. Mũi tên chỉ đạo hàm, thứ mà giá trị không thấy được.
:::

::: example ex:lrs-values (Các giá trị trong những trường khác nhau)
1. *Hai điểm với hai trường khác nhau.* Lấy $X = \{s, \eta\}$ với $R = \mathbb{Z}_{(3)}$ và $K = \mathbb{Q}$. Hàm $5/2$ có giá trị $5/2 \in \mathbb{Q}$ tại $\eta$ và giá trị $1 \in \mathbb{F}_3$ tại $s$, vì $5 = 2$ trong $\mathbb{F}_3$. Hàm $f = 6$ có giá trị $6 \ne 0$ tại $\eta$ và $0$ tại $s$. Vậy $X_f = \{\eta\}$, và nghịch đảo $1/6$ là một hàm trên $\{\eta\}$.
2. *Các hàm lũy linh.* Nếu $f^n = 0$ với một $n$ nào đó thì $f(x)^n = 0$ trong mỗi trường $\kappa(x)$, nên mọi giá trị của $f$ bằng $0$ và $X_f = \varnothing$.
3. *Một hàm có mọi giá trị bằng $0$ mà không lũy linh.* Xét không gian có một điểm và vành $\mathbb{Z}_{(3)}$. Ở đó hàm $3$ có giá trị $0$, và không lũy thừa nào của nó bằng $0$. Với các lược đồ afin, Chương 2 chứng tỏ rằng các hàm có mọi giá trị bằng $0$ chính là các hàm lũy linh.
:::

## Các phần tử lũy đẳng và không gian liên thông

Tập hữu hạn có hai điểm có vành $k \times k$ với [[idempotent-element|phần tử lũy đẳng]] $e = (1, 0)$, tức là $e^2 = e$. Nó bằng $1$ trên một mảnh mở và bằng $0$ trên mảnh kia. Trên một không gian vành địa phương, mọi phần tử lũy đẳng đều có dạng này.

::: proposition prop:lrs-idempotents (Các phần tử lũy đẳng là các tập vừa mở vừa đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một không gian vành địa phương. Ánh xạ $e \mapsto X_e$ là một song ánh từ các phần tử lũy đẳng của $\Gamma(X, \mathcal{O}_X)$ đến các tập con vừa mở vừa đóng của $X$. Ánh xạ ngược gửi $U$ đến hàm bằng $1$ trên $U$ và bằng $0$ trên $X \setminus U$.

Vậy $X$ liên thông và khác rỗng khi và chỉ khi $\Gamma(X, \mathcal{O}_X)$ có đúng hai phần tử lũy đẳng, $0$ và $1$, với $0 \ne 1$.
:::

::: proof
*Các phần tử lũy đẳng của một vành địa phương.* Cho $A$ là một vành địa phương và $e \in A$ với $e^2 = e$. Khi đó $e(1 - e) = 0$. Tổng $e + (1 - e) = 1$ là khả nghịch, nên $e$ và $1 - e$ không cùng thuộc $\mathfrak{m}_A$. Nếu $e$ khả nghịch thì $1 - e = 0$. Nếu $1 - e$ khả nghịch thì $e = 0$. Vậy $0$ và $1$ là các phần tử lũy đẳng duy nhất của $A$, và chúng khác nhau.

*Từ $e$ đến một tập vừa mở vừa đóng.* Cho $e \in \Gamma(X, \mathcal{O}_X)$ là lũy đẳng. Mỗi mầm $e_x$ là một phần tử lũy đẳng của một vành địa phương, nên nó là $0$ hoặc $1$. Do đó $X_e = \{ x : e_x = 1 \}$ và $X_{1 - e} = \{ x : e_x = 0 \}$. Hai tập này rời nhau, hợp của chúng là $X$, và cả hai là mở theo @prop:lrs-invertible. Vậy $X_e$ vừa mở vừa đóng. Mọi mầm của $e$ trên $X_e$ bằng $1$, nên $e = 1$ ở đó, và tương tự $e = 0$ trên phần bù. Vậy $X_e$ xác định $e$.

*Từ một tập vừa mở vừa đóng đến $e$.* Nếu $U$ vừa mở vừa đóng thì $U$ và $X \setminus U$ là một phủ mở của $X$ có giao rỗng. Vậy có đúng một hàm $e$ bằng $1$ trên $U$ và bằng $0$ trên $X \setminus U$. Nó là lũy đẳng, và $X_e = U$, vì $1 \ne 0$ trong mỗi thớ.

*Các không gian liên thông.* Các phần tử lũy đẳng $0$ và $1$ ứng với $\varnothing$ và $X$. Một không gian là liên thông khi và chỉ khi đây là các tập con vừa mở vừa đóng duy nhất của nó (@prop:tcon-clopen), và chúng khác nhau khi và chỉ khi $X$ khác rỗng.
:::

::: example ex:lrs-idempotents (Trở lại với parabol)
Ta xét các vành của @ex:lrs-parabola.

1. Trong $k[x]/(x^2 - 1)$ với $1 + 1 \ne 0$, lớp của $(1 + x)/2$ là lũy đẳng, vì bình phương của nó là $(1 + 2x + x^2)/4 = (2 + 2x)/4$. Nó có giá trị $1$ tại $x = 1$ và $0$ tại $x = -1$.
2. Vành $k[\varepsilon]$ là vành địa phương, nên nó chỉ có các phần tử lũy đẳng $0$ và $1$.
3. Vành $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ là một trường, nên nó là vành của một điểm, với $\kappa(x) = \mathbb{C}$. Một trường có hai phần tử lũy đẳng $0$ và $1$.
:::

Điều kiện các thớ là vành địa phương là cần thiết trong @prop:lrs-idempotents: không gian vành có một điểm và vành $k \times k$ là liên thông, và vành của nó có bốn phần tử lũy đẳng.

::: check chk:lrs-values
1. Trên $X = \{s, \eta\}$ với $R = \mathbb{Z}_{(5)}$ và $K = \mathbb{Q}$, tìm các giá trị của $f = 7/4$ và $g = 10$ tại cả hai điểm, và các tập $X_f$ và $X_g$.
2. Cho $X$ là một không gian vành địa phương có một điểm. Những tập con $X_f$ nào có thể xuất hiện, và với những $f$ nào?
3. Vành $\Gamma(X, \mathcal{C}_X)$ có bao nhiêu phần tử lũy đẳng với $X = \mathbb{R} \setminus \{0, 1\}$?
4. Vì sao $\operatorname{supp} e = X_e$ với một phần tử lũy đẳng $e$?
:::
