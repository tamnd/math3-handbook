---
title: Phạm trù hàm tử
source: content/F6-category-theory/02-functors/06-fnt-functor-categories.md
source_hash: "01614dbc"
translator: agent
reviewed_by: ""
---

Các phép biến đổi tự nhiên hợp thành được với nhau, và mỗi hàm tử có một phép biến đổi đồng nhất. Vậy các hàm tử từ $\mathcal{C}$ đến $\mathcal{D}$ là các vật của một phạm trù. Các phép biến đổi tự nhiên còn hợp thành được theo một cách thứ hai, qua hai hàm tử nối tiếp nhau, và hai cách này tương thích với nhau theo luật hoán đổi.

## Phép hợp thành dọc

Cho $F, G, H \colon \mathcal{C} \to \mathcal{D}$ là các hàm tử, và cho $\alpha \colon F \Rightarrow G$ và $\beta \colon G \Rightarrow H$ là các phép biến đổi tự nhiên. Hợp thành dọc $\beta \circ \alpha \colon F \Rightarrow H$ của chúng có các thành phần $(\beta \circ \alpha)_X = \beta_X \circ \alpha_X$. Nó là tự nhiên: với $f \colon X \to Y$,
$$ H(f) \circ \beta_X \circ \alpha_X = \beta_Y \circ G(f) \circ \alpha_X = \beta_Y \circ \alpha_Y \circ F(f) , $$
theo hình vuông của $\beta$ rồi đến hình vuông của $\alpha$. Phép biến đổi đồng nhất $1_F$ có các thành phần $1_{F(X)}$.

::: definition def:fnt-functor-category (Phạm trù hàm tử)
Cho $\mathcal{C}$ là phạm trù nhỏ và $\mathcal{D}$ là phạm trù nhỏ địa phương. **Phạm trù hàm tử** $[\mathcal{C}, \mathcal{D}]$ có các vật là các hàm tử $\mathcal{C} \to \mathcal{D}$ và các cấu xạ là các phép biến đổi tự nhiên, với phép hợp thành dọc và các phép biến đổi đồng nhất.
:::

::: lean def:fnt-functor-category
:::

Các luật của một phạm trù đúng theo từng thành phần, vì chúng đúng trong $\mathcal{D}$. Các điều kiện về kích thước làm cho mỗi tập hom là một tập. Một phép biến đổi tự nhiên là một họ cấu xạ đánh chỉ số bởi tập các vật của $\mathcal{C}$, nên các phép biến đổi từ $F$ đến $G$ tạo thành một tập con của tích các tập $\mathcal{D}(F(X), G(X))$. Theo @thm:fnt-componentwise-iso, các đẳng cấu của $[\mathcal{C}, \mathcal{D}]$ là các đẳng cấu tự nhiên.

::: example ex:fnt-functor-categories (Các phạm trù hàm tử)
1. $[\mathsf{B}G, \mathsf{Set}]$. Các vật là các tác động của $G$ lên các tập, theo @prop:fnt-actions. Một phép biến đổi tự nhiên $\alpha$ giữa hai tác động lên $X$ và $Y$ có một thành phần, là một ánh xạ $\alpha \colon X \to Y$. Hình vuông tự nhiên của nó ứng với $g$ nói rằng $\alpha(g \cdot x) = g \cdot \alpha(x)$. Vậy các cấu xạ là các ánh xạ đẳng biến, và $[\mathsf{B}G, \mathsf{Set}]$ là phạm trù các $G$-tập.
2. $[\mathsf{2}, \mathsf{Set}]$. Một vật là một ánh xạ $f \colon X_0 \to X_1$. Một cấu xạ từ $f$ đến $g \colon Y_0 \to Y_1$ là một cặp ánh xạ $a_0 \colon X_0 \to Y_0$ và $a_1 \colon X_1 \to Y_1$ với $g \circ a_0 = a_1 \circ f$, tức là một hình vuông giao hoán. Đây là phạm trù các mũi tên của $\mathsf{Set}$.
3. $[\mathcal{I}, \mathcal{D}]$ với một phạm trù rời rạc $\mathcal{I}$. Một hàm tử là một họ các vật $(D_i)_{i \in \mathcal{I}}$, và một phép biến đổi tự nhiên là một họ cấu xạ $D_i \to E_i$ bất kỳ, vì không có hình vuông nào cần kiểm tra. Vậy $[\mathcal{I}, \mathcal{D}]$ là một tích của các bản sao của $\mathcal{D}$.
4. $[\mathsf{1}, \mathcal{D}]$ đẳng cấu với $\mathcal{D}$: một hàm tử từ $\mathsf{1}$ chọn ra một vật, và một phép biến đổi tự nhiên chọn ra một cấu xạ.
:::

Hàm `SetNats` của gói đếm các cấu xạ của $[\mathcal{C}, \mathsf{FinSet}]$ giữa hai hàm tử. Với hàm tử $F \colon \mathsf{2} \to \mathsf{FinSet}$ gửi $0 \to 1$ đến ánh xạ từ một tập $3$ phần tử lên một tập $2$ phần tử, gộp hai điểm làm một, hàm tìm được $15$ phép biến đổi tự nhiên từ $F$ đến $F$. @exr:fnt-count-nats đề nghị bạn tìm chúng bằng tay.

## Phép hợp thành ngang

Bây giờ đặt hai hàm tử nối tiếp nhau. Cho $F, G \colon \mathcal{C} \to \mathcal{D}$ với $\alpha \colon F \Rightarrow G$, và $H, K \colon \mathcal{D} \to \mathcal{E}$ với $\beta \colon H \Rightarrow K$. Các hàm tử hợp thành $H \circ F$ và $K \circ G$ đi từ $\mathcal{C}$ đến $\mathcal{E}$, và có hai đường đi từ $HF(X)$ đến $KG(X)$:
$$ K(\alpha_X) \circ \beta_{F(X)} = \beta_{G(X)} \circ H(\alpha_X) . $$
Hai đường này bằng nhau, vì đẳng thức trên là hình vuông tự nhiên của $\beta$ ứng với cấu xạ $\alpha_X \colon F(X) \to G(X)$.

::: definition def:fnt-horizontal (Phép hợp thành ngang)
**Phép hợp thành ngang** của $\alpha \colon F \Rightarrow G$ và $\beta \colon H \Rightarrow K$ là phép biến đổi tự nhiên $\beta \ast \alpha \colon H \circ F \Rightarrow K \circ G$ có các thành phần $(\beta \ast \alpha)_X = K(\alpha_X) \circ \beta_{F(X)}$.
:::

::: lean def:fnt-horizontal
:::

Nó là tự nhiên: với $f \colon X \to Y$, hình vuông của $\beta \ast \alpha$ tách thành hình vuông của $\alpha$ qua $K$ và hình vuông của $\beta$ tại $F(f)$. Hai trường hợp có tên riêng. Với một hàm tử $H$ và $\alpha \colon F \Rightarrow G$, phép ghép râu $H\alpha = 1_H \ast \alpha$ có các thành phần $H(\alpha_X)$. Với $\beta \colon H \Rightarrow K$ và một hàm tử $F$, phép ghép râu $\beta F = \beta \ast 1_F$ có các thành phần $\beta_{F(X)}$. Định nghĩa nói rằng $\beta \ast \alpha = K\alpha \circ \beta F$.

::: example ex:fnt-horizontal (Các hợp thành ngang)
Cho $\mathcal{D} = \mathcal{E} = \mathsf{B}G$ với một nhóm $G$. Một hàm tử $\mathsf{B}G \to \mathsf{B}G$ là một tự đồng cấu của $G$, và một phép biến đổi tự nhiên $c \colon \chi \Rightarrow \omega$ giữa hai tự đồng cấu như vậy là một phần tử $c$ với $\omega(g) c = c \chi(g)$ với mọi $g$. Cho $\mathcal{C} = \mathsf{1}$. Một hàm tử $\mathsf{1} \to \mathsf{B}G$ chọn ra vật duy nhất, và một phép biến đổi tự nhiên giữa hai hàm tử như vậy là một phần tử bất kỳ $a \in G$. Hợp thành ngang của $a$ và $c$ là $\omega(a) c$, và nó bằng $c \chi(a)$.
:::

## Luật hoán đổi

Bốn phép biến đổi tự nhiên xếp thành một hình vuông có thể được hợp thành theo hai thứ tự. @fig:fnt-interchange vẽ chúng.

::: figure fig:fnt-interchange {fig=f6-fnt-interchange width=0.85}
Ba hàm tử $F, G, H \colon \mathcal{C} \to \mathcal{D}$ với $\alpha \colon F \Rightarrow G$ và $\beta \colon G \Rightarrow H$, và ba hàm tử $I, J, K \colon \mathcal{D} \to \mathcal{E}$ với $\gamma \colon I \Rightarrow J$ và $\delta \colon J \Rightarrow K$. Chương trình kiểm tra luật hoán đổi trong trường hợp của @ex:fnt-horizontal với nhóm $S_3$, cho mọi $\alpha$ và $\beta$, và cho mọi $\gamma$ và $\delta$ giữa năm tự đồng cấu của $S_3$: $2412$ trường hợp.
:::

::: theorem thm:fnt-interchange (Luật hoán đổi)
Trong tình huống của @fig:fnt-interchange,
$$ (\delta \circ \gamma) \ast (\beta \circ \alpha) = (\delta \ast \beta) \circ (\gamma \ast \alpha) . $$
:::

::: proof
Cả hai vế đi từ $I \circ F$ đến $K \circ H$. Tại một vật $X$, vế trái là
$$ K(\beta_X \circ \alpha_X) \circ \delta_{F(X)} \circ \gamma_{F(X)} = K(\beta_X) \circ K(\alpha_X) \circ \delta_{F(X)} \circ \gamma_{F(X)} . $$
Vế phải là $K(\beta_X) \circ \delta_{G(X)} \circ J(\alpha_X) \circ \gamma_{F(X)}$. Hình vuông tự nhiên của $\delta$ ứng với $\alpha_X$ là $K(\alpha_X) \circ \delta_{F(X)} = \delta_{G(X)} \circ J(\alpha_X)$, nên hai vế bằng nhau.
:::

::: lean thm:fnt-interchange
:::

Luật này nói rằng một biểu đồ gồm các hàm tử và các phép biến đổi tự nhiên có một cái hợp thành duy nhất, dù các mảnh của nó được hợp thành theo thứ tự nào. Các phạm trù, các hàm tử và các phép biến đổi tự nhiên tạo thành một cấu trúc có ba tầng, gọi là một 2-phạm trù. Chương 13 gặp lại cấu trúc này trong Mathlib.

::: check chk:fnt-functor-categories
1. Mô tả các vật và các cấu xạ của $[\mathsf{B}(\mathbb{Z}/2), \mathsf{Set}]$.
2. Trong $[\mathsf{2}, \mathsf{Set}]$, khi nào cấu xạ $(a_0, a_1)$ là một đẳng cấu?
3. Cho $\alpha \colon F \Rightarrow G$ và cho $H$ là một hàm tử. Viết thành phần của $H\alpha$ tại $X$, và kiểm tra rằng $H\alpha$ là tự nhiên.
:::
