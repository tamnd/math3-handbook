---
title: "Phạm trù cú pháp"
source: content/F10-topos-theory/10-classifying-toposes/04-clto-syntactic.md
source_hash: "dd305dcf"
translator: agent
reviewed_by: ""
---

Một lý thuyết hình học dựng một phạm trù từ chính các công thức của nó. Các vật của phạm trù này là các công thức trong ngữ cảnh, và các mũi tên của nó là các công thức mà lý thuyết chứng minh được là đồ thị của các hàm. Mục này định nghĩa phạm trù đó và tìm các giới hạn, các ảnh và các hợp của nó bằng suy diễn. Trong suốt mục này, $\mathbb{T}$ là một lý thuyết hình học trên $\Sigma$.

## Vật và mũi tên

Hai công thức trong ngữ cảnh $\{\vec{x} . \varphi\}$ và $\{\vec{x}' . \varphi'\}$ là *tương đương* nếu $\vec{x}$ và $\vec{x}'$ có cùng danh sách các loại và $\mathbb{T}$ chứng minh được $\varphi' \dashv\vdash_{\vec{x}'} \varphi[\vec{x}'/\vec{x}]$. Vậy ta có thể đổi tên các biến của ngữ cảnh. Với mỗi danh sách các loại ta cố định một ngữ cảnh, và ở đó tập $S_\varphi$ của @lem:clto-normal-form đại diện cho lớp của $\varphi$. Khi viết hai vật cùng một lúc, ta chọn các ngữ cảnh của chúng rời nhau.

::: definition def:clto-syntactic-category (Phạm trù cú pháp) {lean="none: chương này không có liên kết với Lean"}
**Phạm trù cú pháp** $\mathcal{C}_{\mathbb{T}}$ của $\mathbb{T}$ có các vật và các mũi tên như sau.

1. Các vật của nó là các lớp tương đương của các công thức hình học trong ngữ cảnh $\{\vec{x} . \varphi\}$.
2. Một mũi tên $\{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ là một lớp, theo tương đương chứng minh được trong $\mathbb{T}$, các công thức hình học $\theta$ trong ngữ cảnh $\vec{x}, \vec{y}$ có ba tính chất:
$$ \begin{aligned} & \theta \vdash_{\vec{x}, \vec{y}} \varphi \wedge \psi , \qquad \varphi \vdash_{\vec{x}} \exists \vec{y} \, \theta , \\ & \theta \wedge \theta[\vec{y}'/\vec{y}] \vdash_{\vec{x}, \vec{y}, \vec{y}'} \vec{y} = \vec{y}' . \end{aligned} $$
3. Hợp thành của $\theta$ với $\eta \colon \{\vec{y} . \psi\} \to \{\vec{z} . \chi\}$ là $\{\vec{x}, \vec{z} . \exists \vec{y} \, (\theta \wedge \eta)\}$. Mũi tên đồng nhất của $\{\vec{x} . \varphi\}$ là $\varphi \wedge \vec{x} = \vec{x}'$.
:::

Tính chất thứ hai nói rằng $\theta$ là *toàn phần*, và tính chất thứ ba nói rằng nó là *đơn trị*. Trong $\mathsf{Set}$, hai tính chất này làm cho $[\![ \theta ]\!]$ là đồ thị của một hàm. @fig:clto-functional cho thấy ba tính chất đó.

::: figure fig:clto-functional {fig=f10-clto-functional width=0.85}
Ba quan hệ từ một tập $X$ có bốn điểm đến một tập $Y$ có ba điểm. Quan hệ thứ nhất là toàn phần và đơn trị, nên nó là đồ thị của một hàm và là một mũi tên của phạm trù cú pháp. Quan hệ thứ hai để một điểm của $X$ không có phần tử tương ứng nào, và quan hệ thứ ba cho một điểm hai phần tử tương ứng. Chương trình kiểm tra hai tính chất này cho mỗi quan hệ.
:::

Ta kiểm tra rằng hợp thành là một mũi tên. Tính chất thứ nhất suy ra từ $\theta \wedge \eta \vdash \varphi \wedge \chi$ theo quy tắc 5. Với tính toàn phần, $\varphi \vdash \exists \vec{y} \, \theta$ và $\theta \vdash \psi \vdash \exists \vec{z} \, \eta$ cho $\varphi \vdash \exists \vec{y} \, (\theta \wedge \exists \vec{z} \, \eta)$. Luật Frobenius cho $\varphi \vdash \exists \vec{y} \, \exists \vec{z} \, (\theta \wedge \eta)$. Với tính đơn trị, luật Frobenius cho
$$ \exists \vec{y} \, (\theta \wedge \eta) \wedge \exists \vec{y}' \, (\theta' \wedge \eta') \vdash \exists \vec{y} \, \exists \vec{y}' \, (\theta \wedge \theta' \wedge \eta \wedge \eta') , $$
trong đó dấu phẩy trên thay $\vec{y}, \vec{z}$ bằng $\vec{y}', \vec{z}'$. Dưới $\exists$, công thức chứng minh được $\vec{y} = \vec{y}'$. Quy tắc đẳng thức khi đó biến $\eta'$ thành $\eta[\vec{z}'/\vec{z}]$, và tính đơn trị của $\eta$ cho $\vec{z} = \vec{z}'$. Quy tắc 5 bỏ $\vec{y}$ và $\vec{y}'$, vì $\vec{z} = \vec{z}'$ không chứa $\vec{y}$.

Phép hợp thành được định nghĩa tốt. Thật vậy, nếu $\theta \dashv\vdash \theta_1$ và $\eta \dashv\vdash \eta_1$, thì $\exists \vec{y} \, (\theta \wedge \eta) \dashv\vdash \exists \vec{y} \, (\theta_1 \wedge \eta_1)$, vì $\wedge$ và $\exists$ bảo toàn $\vdash$. Cả hai hợp thành của ba mũi tên đều tương đương với $\exists \vec{y} \, \exists \vec{z} \, (\theta \wedge \eta \wedge \zeta)$ theo luật Frobenius, nên phép hợp thành có tính kết hợp. Quy tắc đẳng thức cho $\exists \vec{x} \, (\varphi \wedge \vec{x} = \vec{x}' \wedge \theta) \dashv\vdash \theta[\vec{x}'/\vec{x}]$, nên các mũi tên đồng nhất là đơn vị. Các vật trong một ngữ cảnh tạo thành một tập theo @lem:clto-normal-form. Các mũi tên cũng vậy, vì một mũi tên là một lớp các công thức trong ngữ cảnh $\vec{x}, \vec{y}$. Vậy $\mathcal{C}_{\mathbb{T}}$ là nhỏ.

## Giới hạn, ảnh và hợp

Với một công thức $\chi$ có $\chi \vdash_{\vec{x}} \varphi$, công thức $\chi \wedge \vec{x} = \vec{x}'$ là một mũi tên $\{\vec{x} . \chi\} \to \{\vec{x}' . \varphi\}$. Ta gọi nó là *phép bao hàm*. Với một mũi tên $\theta$ như trên và một công thức $\xi \vdash_{\vec{x}} \varphi$, viết
$$ \theta^\ast \chi = \exists \vec{y} \, (\theta \wedge \chi) \text{ với } \chi \vdash_{\vec{y}} \psi , \qquad \exists_\theta \xi = \exists \vec{x} \, (\theta \wedge \xi) . $$

::: proposition prop:clto-syntactic-structure (Cấu trúc của phạm trù cú pháp) {lean="none: chương này không có liên kết với Lean"}
Cho $\theta \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ là một mũi tên của $\mathcal{C}_{\mathbb{T}}$.

1. $\{() . \top\}$ là vật cuối. Tích của $\{\vec{x} . \varphi\}$ và $\{\vec{y} . \psi\}$ là $\{\vec{x}, \vec{y} . \varphi \wedge \psi\}$, với các phép chiếu $\varphi \wedge \psi \wedge \vec{x} = \vec{x}'$ và $\varphi \wedge \psi \wedge \vec{y} = \vec{y}'$. Bộ cân bằng của $\theta$ và $\theta' \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ là phép bao hàm của $\{\vec{x} . \exists \vec{y} \, (\theta \wedge \theta')\}$. Vậy $\mathcal{C}_{\mathbb{T}}$ có các giới hạn hữu hạn, và tích thớ của $\theta$ và $\eta \colon \{\vec{z} . \omega\} \to \{\vec{y} . \psi\}$ là $\{\vec{x}, \vec{z} . \exists \vec{y} \, (\theta \wedge \eta)\}$.
2. Mỗi vật con của $\{\vec{y} . \psi\}$ là phép bao hàm của một $\{\vec{y} . \chi\}$ duy nhất với $\chi \vdash_{\vec{y}} \psi$, sai khác một tương đương chứng minh được. Vậy $\operatorname{Sub}\{\vec{y} . \psi\}$ là thứ tự của các công thức này theo $\vdash_{\vec{y}}$. Nó là một dàn đầy đủ, với $\wedge$ là phép giao và $\bigvee$ là phép hợp.
3. Kéo lùi của vật con $\{\vec{y} . \chi\}$ theo $\theta$ là $\{\vec{x} . \theta^\ast \chi\}$.
4. Vật con nhỏ nhất mà $\theta$ phân tích qua là $\{\vec{y} . \exists \vec{x} \, \theta\}$, gọi là *ảnh* của $\theta$. Tổng quát, $\exists_\theta \dashv \theta^\ast$.
5. Phép kéo lùi theo $\theta$ bảo toàn các phép hợp của các vật con và các ảnh.
:::

::: proof
*1.* Một mũi tên từ $\{\vec{x} . \varphi\}$ đến $\{() . \top\}$ là một công thức $\theta$ trong ngữ cảnh $\vec{x}$ với $\theta \vdash \varphi$ và $\varphi \vdash \theta$, nên nó duy nhất. Hai mũi tên $\alpha$ và $\beta$ từ $\{\vec{w} . \omega\}$ đến các nhân tử cho mũi tên $\alpha \wedge \beta$ đến tích, và đó là mũi tên duy nhất mà các hợp thành của nó với các phép chiếu là $\alpha$ và $\beta$. Với bộ cân bằng, lấy một mũi tên $\alpha \colon \{\vec{w} . \omega\} \to \{\vec{x} . \varphi\}$. Theo tính đơn trị của $\theta$ và $\theta'$, $\exists \vec{x} \, (\alpha \wedge \theta) \dashv\vdash \exists \vec{x} \, (\alpha \wedge \theta')$ khi và chỉ khi $\alpha \vdash \exists \vec{y} \, (\theta \wedge \theta')$. Đó là các mũi tên phân tích qua phép bao hàm. Tích thớ là bộ cân bằng của hai hợp thành từ tích, và công thức của bộ cân bằng cho tích thớ đó.

*2.* Một mũi tên $\mu \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$ là đơn cấu khi và chỉ khi hai phép chiếu từ cặp hạt nhân của nó bằng nhau. Theo phần 1, cặp hạt nhân này là $\{\vec{x}, \vec{x}' . \exists \vec{y} \, (\mu \wedge \mu[\vec{x}'/\vec{x}])\}$. Vậy $\mu$ là đơn cấu khi và chỉ khi $\mu \wedge \mu[\vec{x}'/\vec{x}] \vdash \vec{x} = \vec{x}'$. Khi đó $\mu$, đọc từ $\vec{y}$ sang $\vec{x}$, là một mũi tên $\{\vec{y} . \exists \vec{x} \, \mu\} \to \{\vec{x} . \varphi\}$, nghịch đảo với $\mu$. Vậy $\mu$ đẳng cấu trên $\{\vec{y} . \psi\}$ với phép bao hàm của $\chi = \exists \vec{x} \, \mu$. Một mũi tên trên $\{\vec{y} . \psi\}$ từ phép bao hàm của $\chi$ đến phép bao hàm của $\chi'$ tồn tại khi và chỉ khi $\chi \vdash \chi'$, và nó duy nhất. Các phép hợp tồn tại theo quy tắc 4, trên mỗi tập công thức.

*3.* Tích thớ của $\theta$ và phép bao hàm của $\chi$ là $\{\vec{x}, \vec{y} . \theta \wedge \chi\}$, theo phần 1 và quy tắc đẳng thức. Phép chiếu của nó xuống $\{\vec{x} . \varphi\}$ là đơn cấu, với ảnh $\exists \vec{y} \, (\theta \wedge \chi)$.

*4.* Mũi tên $\theta$ phân tích qua phép bao hàm của $\chi$ khi và chỉ khi $\theta \vdash \chi$, tức là $\exists \vec{x} \, \theta \vdash \chi$ theo quy tắc 5. Theo cùng cách, $\exists \vec{x} \, (\theta \wedge \xi) \vdash \chi$ đúng khi và chỉ khi $\xi \vdash \exists \vec{y} \, (\theta \wedge \chi)$. Chiều từ trái sang phải dùng $\xi \vdash \varphi \vdash \exists \vec{y} \, \theta$ và luật Frobenius. Chiều kia dùng luật Frobenius và tính đơn trị.

*5.* Luật phân phối và sự giao hoán của $\exists$ với $\bigvee$ (trong chứng minh của @lem:clto-normal-form) cho $\theta^\ast \bigvee_i \chi_i \dashv\vdash \bigvee_i \theta^\ast \chi_i$. Với các ảnh, cho $\eta \colon \{\vec{z} . \omega\} \to \{\vec{y} . \psi\}$. Theo phần 1, kéo lùi của nó theo $\theta$ có ảnh $\exists \vec{z} \, \exists \vec{y} \, (\theta \wedge \eta)$ trong ngữ cảnh $\vec{x}$. Theo luật Frobenius, ảnh này là $\exists \vec{y} \, (\theta \wedge \exists \vec{z} \, \eta) = \theta^\ast(\exists \vec{z} \, \eta)$.
:::

## Lý thuyết của một loại không có ký hiệu

::: example ex:clto-bare-sort (Lý thuyết rỗng của một loại)
Cho $\mathbb{T}$ có một loại, không có ký hiệu nào và không có tiên đề nào. Một phép giao $\alpha$ của các phương trình giữa $x_1, \dots, x_n$ cho một quan hệ tương đương $E$ trên $[n]$. Chọn một biến trong mỗi lớp trong số $k$ lớp. Công thức $\alpha \wedge \vec{x} = \vec{x}'$, với $x'_i$ là biến đã chọn của lớp chứa $x_i$, cho một đẳng cấu $\{\vec{x} . \alpha\} \cong \{x_1, \dots, x_k . \top\}$ sau khi đổi tên. Một ánh xạ $u \colon [m] \to [n]$ cho mũi tên $\alpha_u = \bigwedge_j y_j = x_{u(j)}$ từ $\{\vec{x} . \top\}$ đến $\{\vec{y} . \top\}$. Quy tắc đẳng thức cho $\exists \vec{y} \, (\alpha_u \wedge \alpha_v) \dashv\vdash \alpha_{u v}$, nên hợp thành của $\alpha_u$ và $\alpha_v$ là $\alpha_{u v}$.

Mỗi mũi tên $\{\vec{x} . \top\} \to \{\vec{y} . \top\}$ cho bởi một phép giao $\alpha$ của các phương trình là một $\alpha_u$ nào đó. Cho $E$ là quan hệ tương đương của $\alpha$ trên các biến. Theo tính đúng đắn, tính toàn phần đúng trong tập $[n]$ với $x_i = i$. Vậy không có hai $x_i$ nào $E$-tương đương. Tính đơn trị đúng trong tập $[n + 2]$, với hai giá trị mới cho $y_j$. Vậy mỗi $y_j$ là $E$-tương đương với một $x_{u(j)}$. Khi đó $\alpha$ và $\alpha_u$ sinh ra cùng một $E$, và các quy tắc đẳng thức cho $\alpha \dashv\vdash \alpha_u$. Các ánh xạ $u$ khác nhau cho các mũi tên khác nhau, theo tính đúng đắn trong $[n]$. Vậy các công thức $\{\vec{x} . \top\}$, với các mũi tên cho bởi các phép giao của các phương trình, tạo thành một phạm trù tương đương với $\mathsf{FinSet}^{\mathrm{op}}$, site của Mục 10.1.
:::

::: check chk:clto-syntactic
1. Trong lý thuyết nhóm, viết mũi tên $\{x, y . \top\} \to \{z . \top\}$ của phép nhân. Kiểm tra rằng nó toàn phần và đơn trị.
2. Chỉ ra rằng mũi tên $\{x . \top\} \to \{() . \top\}$ trong lý thuyết rỗng của một loại không phải là một đẳng cấu.
:::
