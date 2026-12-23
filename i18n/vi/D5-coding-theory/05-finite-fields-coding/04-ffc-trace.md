---
title: "Vết"
source: content/D5-coding-theory/05-finite-fields-coding/04-ffc-trace.md
source_hash: "ccb63db6"
translator: agent
reviewed_by: ""
---

Vết đưa một phần tử của $\mathbb{F}_{q^m}$ xuống $\mathbb{F}_q$. Nhờ vết, các mã trên byte cho ta các mã trên bit. Trong mục này $F = \mathbb{F}_{q^m}$.

## Giá trị trong trường nhỏ

Với $a \in F$, [[field-trace|vết của mở rộng]] $\operatorname{Tr}(a)$ là vết của ánh xạ tuyến tính $x \mapsto ax$ trên $F$, xét như một không gian trên $\mathbb{F}_q$. Các tự đẳng cấu của $F$ trên $\mathbb{F}_q$ là các lũy thừa của $a \mapsto a^q$ (@thm:ffld-galois-cyclic). Vậy @prop:kumm-norm-product cho
$$ \operatorname{Tr}(a) = a + a^q + a^{q^2} + \dots + a^{q^{m-1}} . $$ {#eq:ffc-trace}

::: proposition prop:ffc-trace-onto (Vết tuyến tính và là toàn ánh)
Vết $\operatorname{Tr} \colon F \to \mathbb{F}_q$ là $\mathbb{F}_q$-tuyến tính, và nó nhận mỗi giá trị trong $\mathbb{F}_q$ đúng $q^{m-1}$ lần. Với mọi $a$, ta có $\operatorname{Tr}(a^q) = \operatorname{Tr}(a)$.
:::

::: proof
Vết của một ánh xạ tuyến tính phụ thuộc tuyến tính vào ánh xạ đó, và ánh xạ từ $a$ tới phép nhân với $a$ cũng tuyến tính. Vì $a^{q^m} = a$, việc thay $a$ bởi $a^q$ chỉ hoán vị các số hạng của @eq:ffc-trace. Tổng đó là một đa thức bậc $q^{m-1} < q^m$ theo $a$, nên nó không bằng không tại mọi $a$. Một ánh xạ tuyến tính khác không vào một không gian một chiều là toàn ánh. Hạt nhân của nó có số chiều $m - 1$, và mỗi giá trị được nhận trên một lớp kề của hạt nhân.
:::

::: lean prop:ffc-trace-onto
:::

Phần tử 1 không nhất thiết có vết khác không. Ta có $\operatorname{Tr}(1) = m$ trong $\mathbb{F}_q$, và số này bằng 0 khi đặc số chia hết $m$, như với $\mathbb{F}_{16}$ trên $\mathbb{F}_2$ (@fig:ffc-trace).

::: figure fig:ffc-trace {fig=d5-ffc-trace width=0.75}
Vết từ $\mathbb{F}_{16}$ xuống $\mathbb{F}_2$ của các phần tử $\alpha^k$ trong @ex:ffld-f16 và của 0, ở tâm. Các điểm tô đặc có vết 1. Đó là các liên hợp của $\alpha^3$ và của $\alpha^7$.
:::

## Mọi phiếm hàm tuyến tính đều là một vết

::: theorem thm:ffc-trace-functionals (Phiếm hàm và vết)
Với mọi ánh xạ $\mathbb{F}_q$-tuyến tính $\lambda \colon F \to \mathbb{F}_q$, có đúng một $a \in F$ sao cho $\lambda(x) = \operatorname{Tr}(ax)$ với mọi $x \in F$.
:::

::: proof
Với $a \in F$, đặt $\lambda_a(x) = \operatorname{Tr}(ax)$. Ánh xạ $a \mapsto \lambda_a$ đi từ $F$ vào [[dual-space|không gian đối ngẫu]] của nó trên $\mathbb{F}_q$, và nó tuyến tính. Nếu $a \ne 0$ thì $ax$ chạy qua toàn bộ $F$, nên theo @prop:ffc-trace-onto có một giá trị $\lambda_a(x)$ khác 0. Vậy ánh xạ là đơn ánh. Hai không gian đều có số chiều $m$, nên nó là một song ánh.
:::

::: lean thm:ffc-trace-functionals
:::

::: definition def:ffc-trace-dual (Cơ sở đối ngẫu theo vết)
Cho $\beta_1, \dots, \beta_m$ là một cơ sở của $F$ trên $\mathbb{F}_q$. Một **cơ sở đối ngẫu theo vết** của nó là một danh sách $\gamma_1, \dots, \gamma_m$ trong $F$ sao cho $\operatorname{Tr}(\gamma_i \beta_j)$ bằng 1 khi $i = j$ và bằng 0 khi $i \ne j$.
:::

::: lean def:ffc-trace-dual
:::

::: proposition prop:ffc-trace-dual (Cơ sở đối ngẫu theo vết tồn tại và duy nhất)
Mỗi cơ sở $\beta_1, \dots, \beta_m$ của $F$ trên $\mathbb{F}_q$ có đúng một cơ sở đối ngẫu theo vết $\gamma_1, \dots, \gamma_m$. Nó là một cơ sở của $F$ trên $\mathbb{F}_q$, và với mọi $x \in F$
$$ x = \operatorname{Tr}(\gamma_1 x)\, \beta_1 + \dots + \operatorname{Tr}(\gamma_m x)\, \beta_m . $$ {#eq:ffc-trace-coordinates}
:::

::: proof
Điều kiện nói rằng phiếm hàm $x \mapsto \operatorname{Tr}(\gamma_i x)$ nhận giá trị 1 tại $\beta_i$ và 0 tại các $\beta_j$ khác. Có đúng một phiếm hàm như vậy, là phần tử thứ $i$ của [[dual-basis|cơ sở đối ngẫu]] trong không gian đối ngẫu (@thm:dual-basis). Theo @thm:ffc-trace-functionals, nó đến từ đúng một $\gamma_i$. Song ánh $a \mapsto \lambda_a$ tuyến tính, nên các $\gamma_i$ tạo thành một cơ sở. Giá trị của phiếm hàm đối ngẫu thứ $i$ tại $x$ là tọa độ thứ $i$ của $x$, và đó chính là @eq:ffc-trace-coordinates.
:::

::: lean prop:ffc-trace-dual
:::

::: example ex:ffc-dual-f4 (Cơ sở đối ngẫu theo vết của trường có bốn phần tử)
Cho $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ với $\alpha^2 = \alpha + 1$, trên $\mathbb{F}_2$. Khi đó 1 có vết 0, còn $\alpha$ và $\alpha^2$ có vết 1. Cơ sở đối ngẫu theo vết của $1, \alpha$ là $\alpha^2, 1$. Cơ sở $\alpha, \alpha^2$ là cơ sở đối ngẫu theo vết của chính nó, vì $\alpha \cdot \alpha^2 = 1$ có vết 0, còn các bình phương $\alpha^2$ và $\alpha^4 = \alpha$ có vết 1.
:::

Chương 7 dùng @thm:ffc-trace-functionals để chứng minh định lý Delsarte về các mã trên một trường nhỏ hơn.

::: check chk:ffc-trace
1. Có bao nhiêu phần tử của $\mathbb{F}_{256}$ có vết 1 trên $\mathbb{F}_2$, và bao nhiêu phần tử có vết 1 trên $\mathbb{F}_{16}$?
2. Với những $a$ nào thì $\operatorname{Tr}(ax) = 0$ với mọi $x$?
3. Vết từ $\mathbb{F}_9$ xuống $\mathbb{F}_3$ của $1$ và của $i$ là gì, với $i^2 = -1$?
:::
