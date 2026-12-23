---
title: "Một tích chuyển động"
source: content/A10-homological-algebra/07-lie-hochschild/01-lieh-opening.md
source_hash: "5ea81807"
translator: agent
reviewed_by: ""
---

## Hai đại số có số chiều nhỏ

Cho $k$ là một trường. Đại số $k[x]/(x^2)$ có cơ sở $1, x$ và một quy tắc duy nhất $x^2 = 0$. Thay quy tắc này bằng $x^2 = t$ với một số $t \in k$. Gọi đại số này là $A_t$. Cơ sở của nó vẫn là $1, x$. Với $k = \mathbb{C}$ và $t \neq 0$, nó là $\mathbb{C}[x]/((x - \sqrt{t})(x + \sqrt{t}))$, tức là $\mathbb{C} \times \mathbb{C}$ theo định lý số dư Trung Hoa. Vậy đại số thay đổi ngay khi $t$ rời khỏi $0$ (@fig:lieh-opening).

Thử điều tương tự với đại số $M_2(k)$ các ma trận $2 \times 2$. Một tích mới gần tích cũ có dạng
$$ a \ast b = ab + t\,m_1(a, b) + t^2m_2(a, b) + \cdots , $$ {#eq:lieh-opening}
với các ánh xạ song tuyến tính $m_i$. Ánh xạ $m_1$ có $64$ hệ số. Nhưng mọi tích kết hợp có dạng này là tích cũ, viết trong các tọa độ khác.

Làm việc modulo $t^2$, nên chỉ $m_1$ có vai trò. So sánh các hệ số của $t$ trong $(a \ast b) \ast c$ và $a \ast (b \ast c)$. Chúng bằng nhau đúng khi
$$ a\,m_1(b, c) - m_1(ab, c) + m_1(a, bc) - m_1(a, b)\,c = 0 \qquad \text{với mọi } a, b, c . $$ {#eq:lieh-opening-cocycle}
Một phép đổi tọa độ $a \mapsto a + t\varphi(a)$ với một ánh xạ tuyến tính $\varphi$ cộng vào $m_1$ ánh xạ song tuyến tính
$$ (a, b) \mapsto a\,\varphi(b) - \varphi(ab) + \varphi(a)\,b . $$ {#eq:lieh-opening-coboundary}
Vậy các tích modulo $t^2$, sai khác một phép đổi tọa độ, là các nghiệm của các phương trình tuyến tính @eq:lieh-opening-cocycle modulo các ánh xạ @eq:lieh-opening-coboundary. Đây là một nhóm đối đồng điều. Với $A = k[x]/(x^2)$, tích $x \ast x = t$ có $m_1(x, x) = 1$. Một ánh xạ @eq:lieh-opening-coboundary có tại $(x, x)$ giá trị $2x\varphi(x) - \varphi(0)$, là một bội của $x$. Vậy $m_1$ không có dạng này.

Công thức @eq:lieh-opening-cocycle trông giống các đối chu trình của một nhóm (Chương 6), và các đại số Lie có một dạng thứ ba. Cả ba là các nhóm $\operatorname{Ext}$ trên một vành thích hợp.

::: check chk:lieh-opening
1. Suy ra @eq:lieh-opening-cocycle.
2. Với các $t \in \mathbb{R}$ nào thì đại số $A_t$ trên $\mathbb{R}$ là một trường?
3. Cho $A = k$. Chỉ ra rằng mọi $m_1$ song tuyến tính có dạng @eq:lieh-opening-coboundary.
:::
