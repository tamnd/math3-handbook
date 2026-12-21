---
title: "Độ cong pháp tuyến"
source: content/G3-curves-and-surfaces/05-gauss-map/03-gmap-normal-curvature.md
source_hash: "1bac6342"
translator: agent
reviewed_by: ""
---

Một đường cong trên một mặt uốn cong vì hai lý do. Nó có thể uốn cong bên trong mặt, như một vĩ tuyến uốn cong trên mặt cầu, và nó uốn cong vì chính mặt uốn cong trong không gian. Lý do thứ hai cho độ cong pháp tuyến, và độ cong này chỉ phụ thuộc vào phương tiếp tuyến của đường cong, không phụ thuộc vào gì khác.

## Độ cong pháp tuyến của một đường cong

Trong chương này $\mathbf{N}$ là pháp tuyến của mặt, nên ta viết $\mathbf{n}$ cho pháp tuyến chính của một đường cong, tức vectơ được gọi là $\mathbf{N}$ trong hệ khung Frenet của Chương 1. Cho $\boldsymbol{\alpha}$ là một đường cong trên $S$, được tham số hóa theo độ dài cung, với $\boldsymbol{\alpha}(0) = \mathbf{p}$ và tiếp vectơ đơn vị $\mathbf{T} = \boldsymbol{\alpha}'(0)$. Ở chỗ [[curvature|độ cong]] $\kappa$ của nó khác không, $\boldsymbol{\alpha}'' = \kappa\,\mathbf{n}$.

::: definition def:gmap-normal-curvature (Độ cong pháp tuyến)
**Độ cong pháp tuyến** của $\boldsymbol{\alpha}$ tại $\mathbf{p}$ là thành phần của gia tốc của nó theo pháp tuyến của mặt,
$$ k_n = \langle \boldsymbol{\alpha}''(0), \mathbf{N}(\mathbf{p}) \rangle = \kappa \cos\theta , $$ {#eq:gmap-kn}
trong đó $\theta$ là góc giữa $\mathbf{n}$ và $\mathbf{N}(\mathbf{p})$. Khi $\kappa = 0$ ta có $k_n = 0$.
:::

::: lean def:gmap-normal-curvature
:::

Độ cong pháp tuyến là độ cong của đường cong khi nhìn từ bên cạnh, theo phương $\mathbf{T}$: gia tốc của nó được chiếu lên đường thẳng của $\mathbf{N}$. Phần còn lại của $\boldsymbol{\alpha}''$ nằm trong mặt phẳng tiếp xúc, và Chương 8 nghiên cứu nó dưới tên độ cong trắc địa. Giống như $\mathbf{N}$, số $k_n$ đổi dấu theo định hướng.

## Định lý Meusnier

Tiếp tuyến $\boldsymbol{\alpha}'(s)$ trực giao với $\mathbf{N}(\boldsymbol{\alpha}(s))$ với mỗi $s$. Đạo hàm của $\langle \boldsymbol{\alpha}', \mathbf{N} \circ \boldsymbol{\alpha} \rangle = 0$ tại $s = 0$ là $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle + \langle \mathbf{T}, d\mathbf{N}_{\mathbf{p}}(\mathbf{T}) \rangle = 0$, nên
$$ k_n = -\langle d\mathbf{N}_{\mathbf{p}}(\mathbf{T}), \mathbf{T} \rangle = II_{\mathbf{p}}(\mathbf{T}) . $$ {#eq:gmap-kn-second}
Vế phải chỉ phụ thuộc vào $\mathbf{T}$. Đây là nửa đầu của định lý tiếp theo, được minh họa trong @fig:gmap-meusnier.

::: theorem thm:gmap-meusnier (Meusnier)
Mọi đường cong trên $S$ đi qua $\mathbf{p}$ với cùng tiếp vectơ đơn vị $\mathbf{T}$ đều có cùng độ cong pháp tuyến $II_{\mathbf{p}}(\mathbf{T})$. Nếu $k_n = II_{\mathbf{p}}(\mathbf{T}) \ne 0$, các đường tròn mật tiếp tại $\mathbf{p}$ của mọi đường cong như thế với $\kappa \ne 0$ nằm trên mặt cầu tâm $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_n$ bán kính $1/\lvert k_n \rvert$.
:::

::: proof
Khẳng định thứ nhất là @eq:gmap-kn-second. Với khẳng định thứ hai, cho $\boldsymbol{\alpha}$ là một đường cong như thế với $\kappa \ne 0$, và cho $\mathbf{c} = \mathbf{p} + \mathbf{n}/\kappa$ là tâm của [[osculating-circle|đường tròn mật tiếp]] của nó. Đường tròn có bán kính $\rho = 1/\kappa$ và nằm trong mặt phẳng qua $\mathbf{p}$ sinh bởi $\mathbf{T}$ và $\mathbf{n}$. Đặt $\mathbf{o} = \mathbf{p} + \mathbf{N}/k_n$ và $R = 1/\lvert k_n \rvert$. Vectơ $\mathbf{o} - \mathbf{c} = \mathbf{N}/k_n - \mathbf{n}/\kappa$ trực giao với $\mathbf{T}$, và theo @eq:gmap-kn,
$$ \langle \mathbf{o} - \mathbf{c}, \mathbf{n} \rangle = \frac{\cos\theta}{k_n} - \frac{1}{\kappa} = 0 . $$
Vậy $\mathbf{o} - \mathbf{c}$ trực giao với mặt phẳng của đường tròn. Mỗi điểm $\mathbf{q}$ của đường tròn có $\lVert \mathbf{q} - \mathbf{o} \rVert^2 = \rho^2 + \lVert \mathbf{c} - \mathbf{o} \rVert^2$, và
$$ \lVert \mathbf{c} - \mathbf{o} \rVert^2 = \frac{1}{\kappa^2} - \frac{2\cos\theta}{\kappa k_n} + \frac{1}{k_n^2} = \frac{1}{k_n^2} - \frac{1}{\kappa^2} , $$
cũng nhờ $\cos\theta = k_n/\kappa$. Vậy $\lVert \mathbf{q} - \mathbf{o} \rVert^2 = R^2$.
:::

::: lean thm:gmap-meusnier
:::

Mặt cầu của định lý là mặt cầu Meusnier tại $\mathbf{p}$ theo phương $\mathbf{T}$. Cả hai phần của khẳng định thường được gọi là **định lý Meusnier**. Bán kính cong $1/\kappa = \cos\theta / k_n$ của một đường cong lớn nhất khi $\theta = 0$, tức là khi mặt phẳng mật tiếp của nó chứa $\mathbf{N}$. Một mặt phẳng nghiêng khỏi $\mathbf{N}$ một góc $\theta$ cắt mặt theo một đường cong cong hơn, với hệ số $1/\cos\theta$.

::: figure fig:gmap-meusnier {fig=g3-gmap-meusnier width=1.0}
Định lý Meusnier trên paraboloid $z = x^2/2 + y^2/5$ tại điểm thấp nhất $\mathbf{p}$ của nó, theo phương $\mathbf{T} = (1, 0, 0)$, nơi $k_n = 1$. Bên trái: các thiết diện bởi các mặt phẳng qua tiếp tuyến lập với $\mathbf{N}$ các góc $0^\circ$, $35^\circ$ và $60^\circ$, cùng các đường tròn mật tiếp của chúng (nét đứt), nằm trên mặt cầu bán kính $1$ tâm $\mathbf{p} + \mathbf{N}$. Bên phải: hình nhìn dọc theo $\mathbf{T}$, trong đó các đường tròn là các dây cung của một đường tròn lớn của mặt cầu.
:::

## Các thiết diện pháp tuyến

Đường cong với $\theta = 0$ là đường cong bị cắt ra bởi mặt phẳng chứa $\mathbf{N}$. Với mỗi vectơ đơn vị $\mathbf{T} \in T_{\mathbf{p}}S$, mặt phẳng qua $\mathbf{p}$ sinh bởi $\mathbf{T}$ và $\mathbf{N}(\mathbf{p})$ là [mặt phẳng pháp tuyến]{.idx} theo phương $\mathbf{T}$, và đường cong của nó trên $S$ là [thiết diện pháp tuyến]{.idx}.

::: proposition prop:gmap-normal-sections (Các thiết diện pháp tuyến)
Gần $\mathbf{p}$, mặt phẳng pháp tuyến theo phương $\mathbf{T}$ cắt $S$ theo một đường cong chính quy đi qua $\mathbf{p}$ với tiếp tuyến $\mathbf{T}$. Độ cong của nó tại $\mathbf{p}$ là $\lvert II_{\mathbf{p}}(\mathbf{T}) \rvert$, và khi $II_{\mathbf{p}}(\mathbf{T}) \ne 0$, đường cong uốn về phía $\mathbf{N}$ nếu $II_{\mathbf{p}}(\mathbf{T}) > 0$ và uốn ra xa $\mathbf{N}$ nếu $II_{\mathbf{p}}(\mathbf{T}) < 0$.
:::

::: proof
Dùng tọa độ của @prop:gmap-height, với $S$ là đồ thị của $h$ gần $\mathbf{p} = \mathbf{0}$, và viết $\mathbf{T} = (\cos\phi, \sin\phi, 0)$. Mặt phẳng pháp tuyến là tập các điểm $(t\cos\phi, t\sin\phi, z)$. Một điểm của đồ thị nằm trong nó khi và chỉ khi nó có dạng
$$ \boldsymbol{\beta}(t) = \big( t\cos\phi, \ t\sin\phi, \ h(t\cos\phi, t\sin\phi) \big) , $$
với $t$ gần $0$, và $\boldsymbol{\beta}$ là một đường cong chính quy. Tại $t = 0$ nó có $\boldsymbol{\beta}'(0) = \mathbf{T}$, một vectơ đơn vị, và $\boldsymbol{\beta}''(0) = (0, 0, II_{\mathbf{p}}(\mathbf{T}))$ theo @eq:gmap-height. Vậy $\boldsymbol{\beta}''(0) \times \boldsymbol{\beta}'(0)$ có độ dài $\lvert II_{\mathbf{p}}(\mathbf{T}) \rvert$, chính là độ cong tại $t = 0$ (@thm:scv-any-parameter). Gia tốc hướng theo $+\mathbf{N}$ hoặc $-\mathbf{N}$ tùy theo dấu của $II_{\mathbf{p}}(\mathbf{T})$.
:::

@fig:gmap-normal-sections cho thấy các thiết diện pháp tuyến của mặt yên ngựa $z = (x^2 - y^2)/2$ tại gốc tọa độ. Tại đó $II(\cos\phi, \sin\phi, 0) = \cos^2\phi - \sin^2\phi = \cos 2\phi$, nên các thiết diện uốn lên với $\lvert\phi\rvert < 45^\circ$, thẳng đến cấp hai tại $45^\circ$, và uốn xuống khi vượt quá góc đó.

::: figure fig:gmap-normal-sections {fig=g3-gmap-normal-sections width=1.0}
Bên trái: các thiết diện pháp tuyến của mặt yên ngựa $z = (x^2 - y^2)/2$ tại gốc tọa độ, theo các phương lập với trục $x$ các góc $0^\circ$, $30^\circ$, $45^\circ$, $60^\circ$ và $90^\circ$. Bên phải: mỗi thiết diện được vẽ trong mặt phẳng của riêng nó, là parabol $z = \cos(2\phi)\,t^2/2$ với độ cong $\lvert\cos 2\phi\rvert$ tại đỉnh.
:::

Vậy dạng cơ bản thứ hai tại $\mathbf{p}$ được biết ngay khi ta biết độ cong của các thiết diện pháp tuyến, kèm theo dấu của chúng. Mục tiếp theo hỏi theo những phương nào các độ cong này lớn nhất và nhỏ nhất.

::: check chk:gmap-normal-curvature
1. Trên mặt trụ $x^2 + y^2 = r^2$ với pháp tuyến hướng ra ngoài, tìm độ cong pháp tuyến của đường xoắn ốc $t \mapsto (r\cos t, r\sin t, ct)$.
2. Một đường cong trên mặt cầu đơn vị có $\kappa = 2$ tại một điểm. Mặt phẳng mật tiếp của nó cắt pháp tuyến của mặt cầu dưới góc nào?
:::
