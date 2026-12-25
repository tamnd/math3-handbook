---
title: "Liên kết: bậc siêu việt"
source: content/G6-riemann-surfaces/08-algebraic-curves/08-acrv-link-a5.md
source_hash: "fc1f69e6"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của A5. Các chương sau không phụ thuộc vào mục này.

## Các trường xuất hiện {#sec:acrv-link-a5-fields link=A5}

Những trường nào là trường hàm của các mặt Riemann compact? Theo ngôn ngữ của A5, @thm:acrv-finite-extension nói rằng $\mathcal{M}(X)$ là một mở rộng hữu hạn của $\mathbb{C}(f)$ (@def:fext-finite), và $f$ siêu việt trên $\mathbb{C}$ (@def:fext-algebraic). Vậy $\{ f \}$ là một cơ sở siêu việt của $\mathcal{M}(X)$ trên $\mathbb{C}$ (@def:aclo-basis), và bậc siêu việt bằng $1$. Điều ngược lại cũng đúng.

::: proposition prop:acrv-transcendence (Các trường có bậc siêu việt 1) {lean="none: Mathlib không dựng một mặt Riemann compact từ một trường hàm có bậc siêu việt 1"}
Cho $L/\mathbb{C}$ là một mở rộng trường được sinh bởi hữu hạn phần tử và có bậc siêu việt $1$. Khi đó $L$ đẳng cấu trên $\mathbb{C}$ với $\mathcal{M}(X)$ cho một mặt Riemann compact $X$ nào đó, duy nhất sai khác một ánh xạ song chỉnh hình.
:::

::: proof
Cho $\{ x \}$ là một cơ sở siêu việt. Khi đó $L$ được sinh trên $\mathbb{C}(x)$ bởi hữu hạn phần tử đại số, nên $L/\mathbb{C}(x)$ hữu hạn. Đặc số bằng $0$, nên mở rộng này tách được, và @thm:sepn-primitive-element cho một $w$ với $L = \mathbb{C}(x)(w)$. Cho $m$ là đa thức tối tiểu của $w$ trên $\mathbb{C}(x)$ (@def:fext-minimal-polynomial). Như trong chứng minh của @thm:acrv-primitive, $m$ bằng một nhân tử trong $\mathbb{C}(x)$ nhân với một đa thức bất khả quy $P \in \mathbb{C}[x, y]$, và $L \cong \mathbb{C}(x)[y]/(P)$. Theo phần 2 của @thm:acrv-equivalence, trường này là $\mathcal{M}(X_P)$, và phần 1 cho tính duy nhất.
:::

Vậy các mặt Riemann compact, sai khác ánh xạ song chỉnh hình, chính là các trường này, sai khác đẳng cấu trên $\mathbb{C}$. Với một mặt siêu eliptic, mở rộng $\mathcal{M}(X)$ của $\mathbb{C}(x)$ có bậc $2$, và nhóm Galois của nó được sinh bởi $y \mapsto -y$.
