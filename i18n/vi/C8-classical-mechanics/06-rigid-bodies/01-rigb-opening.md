---
title: "Các vị trí của một vật rắn"
source: content/C8-classical-mechanics/06-rigid-bodies/01-rigb-opening.md
source_hash: "45fe6071"
translator: agent
reviewed_by: ""
---

Một cuốn sách có quá nhiều nguyên tử để theo dõi, nhưng vị trí của nó chỉ cần vài con số. Mục này thay cuốn sách bằng một phép quay [@arnold1989, §28].

## Một phép quay cho cả vật

::: definition def:rigb-rigid-body (Vật rắn với một điểm cố định)
Một **vật rắn** với điểm cố định $\mathbf{0}$ là một hệ hữu hạn các điểm có các khối lượng $m_i > 0$ và các vectơ $\mathbf{b}_i \in \mathbb{R}^3$, không cùng nằm trên một đường thẳng qua $\mathbf{0}$. Các vị trí của nó là
$$ \mathbf{x}_i = R\,\mathbf{b}_i \qquad \text{với mọi } i, \text{ với cùng một phép quay } R \in SO(3) . $$ {#eq:rigb-position}
Vectơ $\mathbf{b}_i$ không phụ thuộc vào thời gian.
:::

::: lean def:rigb-rigid-body
:::

Một vật có mật độ liên tục $\rho$ trên một miền $D$ được xét theo cùng cách. Các tổng $\sum_i m_i(\dots)$ trở thành các tích phân $\int_D (\dots)\,\rho\,d\mathbf{b}$, và ta viết các tổng cho cả hai.

Theo phần 4 của @ex:lagm-spaces không gian cấu hình là $Q = SO(3)$. Ở đó cần điều kiện về đường thẳng. Nếu mọi $\mathbf{b}_i$ nằm trên một đường thẳng, thì một phép quay quanh đường thẳng này không dời điểm nào, và các $R$ khác nhau cho cùng một vị trí. Trong trường hợp còn lại, hai trong các vectơ $\mathbf{b}_i$ là độc lập, và các ảnh của chúng xác định $R$. Hơn nữa $R \mapsto (R\mathbf{b}_i)_i$ là một phép nhúng của đa tạp compact $SO(3)$ của @thm:smf-so3. Vi phân của nó là đơn ánh, vì để $\mathbf{w} \times \mathbf{b}_i = \mathbf{0}$ với mọi $i$ thì cần $\mathbf{w} = \mathbf{0}$. Vậy $Q$ có số chiều $3$.

Một cuốn sách trong không trung không có điểm cố định. Khối tâm của nó chuyển động như một điểm có khối lượng $m$, và chuyển động quay quanh khối tâm là một bài toán riêng: @exr:rigb-konig tách Lagrangian thành hai phần. Vậy với một vật tự do ta đặt $\mathbf{0}$ tại khối tâm.

## Hai hệ quy chiếu

::: definition def:rigb-frames (Hệ quy chiếu gắn với vật và hệ quy chiếu không gian)
Cơ sở trực chuẩn cố định $\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ của $\mathbb{R}^3$ là **hệ quy chiếu không gian**. Tại vị trí $R$, **hệ quy chiếu gắn với vật** là cơ sở $R\mathbf{e}_1, R\mathbf{e}_2, R\mathbf{e}_3$, quay cùng với vật. Nếu một vectơ có các thành phần $\mathbf{v}$ trong hệ quy chiếu không gian, thì các thành phần của nó trong hệ quy chiếu gắn với vật là $R^{\mathsf T}\mathbf{v}$.
:::

::: lean def:rigb-frames
:::

Vậy một điểm của vật có các thành phần không đổi $\mathbf{b}$ trong hệ quy chiếu gắn với vật và các thành phần thay đổi $\mathbf{x} = R\mathbf{b}$ trong hệ quy chiếu không gian, như trong @fig:rigb-frames. Ma trận $R$ biến các thành phần trong vật thành các thành phần trong không gian. Trong chương này một vectơ có chỉ số $s$ chứa các thành phần trong không gian, còn $\boldsymbol{\Omega}$, $\mathbf{M}$ và $\boldsymbol{\gamma}$ chứa các thành phần trong vật.

::: figure fig:rigb-frames {fig=c8-rigb-frames width=0.7}
Hệ quy chiếu không gian (mảnh) và hệ quy chiếu gắn với vật (đậm) tại một vị trí $R$. Điểm này có các thành phần $\mathbf{b} = (0.7, 0.5, 0.6)$ trong hệ quy chiếu gắn với vật, được đọc dọc theo $R\mathbf{e}_1$ rồi dọc theo đường đi đứt nét. Trong hệ quy chiếu không gian các thành phần của nó là $\mathbf{x} = R\mathbf{b}$.
:::

## Các góc Euler

Ba góc là một cách thường dùng để ghi $R$.

::: definition def:rigb-euler-angles (Góc Euler)
Các **góc Euler** $\varphi, \theta, \psi$ của một phép quay là các số có $0 \le \theta \le \pi$ và
$$ R = R(\mathbf{e}_3, \varphi)\,R(\mathbf{e}_1, \theta)\,R(\mathbf{e}_3, \psi) . $$ {#eq:rigb-euler-angles}
:::

::: lean def:rigb-euler-angles
:::

Hãy đọc từ phải sang: quay một góc $\psi$ quanh trục thứ ba, nghiêng một góc $\theta$ quanh trục thứ nhất, và quay một góc $\varphi$ quanh trục thứ ba, luôn với các trục của hệ quy chiếu không gian. @fig:rigb-euler-angles cho thấy kết quả. Các cuốn sách khác dùng những bộ ba trục khác, nên hãy tìm công thức trước khi bạn dùng một bảng. Trục thứ ba của vật chỉ theo hướng
$$ R\mathbf{e}_3 = (\sin\theta\sin\varphi, \; -\sin\theta\cos\varphi, \; \cos\theta) . $$ {#eq:rigb-axis}
Vậy $\theta$ là góc của nó với phương thẳng đứng.

::: figure fig:rigb-euler-angles {fig=c8-rigb-euler-angles width=0.65}
Các góc Euler $\varphi = 50°$, $\theta = 40°$, $\psi = 60°$. Góc $\varphi$ quay $\mathbf{e}_1$ đến đường đứt nét, nơi đĩa nằm ngang và đĩa nghiêng gặp nhau, $\theta$ làm trục nghiêng quanh đường này, và $\psi$ quay vật quanh trục của chính nó.
:::

::: proposition prop:rigb-euler-chart (Nơi các góc Euler là các tọa độ)
Cho $C_+$ và $C_-$ là các tập gồm mọi $R \in SO(3)$ có $R\mathbf{e}_3 = \mathbf{e}_3$ và có $R\mathbf{e}_3 = -\mathbf{e}_3$. Chúng là hai đường tròn. Công thức @eq:rigb-euler-angles cho một vi phôi từ $S^1 \times (0, \pi) \times S^1$ lên $SO(3)$ bỏ đi $C_+$ và $C_-$.
:::

::: proof
Một phép quay giữ cố định $\mathbf{e}_3$ là $R(\mathbf{e}_3, \alpha)$ với một $\alpha$ duy nhất modulo $2\pi$. Vậy $C_+$ là một đường tròn, và $C_- = R(\mathbf{e}_1, \pi)\,C_+$ cũng vậy.

Cho $R \notin C_+ \cup C_-$. Theo @eq:rigb-axis vectơ $R\mathbf{e}_3 \ne \pm\mathbf{e}_3$ xác định $\theta \in (0, \pi)$, rồi xác định $\varphi$ modulo $2\pi$. Phép quay $R(\mathbf{e}_1, \theta)^{\mathsf T}R(\mathbf{e}_3, \varphi)^{\mathsf T}R$ giữ cố định $\mathbf{e}_3$, nên nó là $R(\mathbf{e}_3, \psi)$ với một $\psi$ duy nhất modulo $2\pi$. Vậy ánh xạ trơn này là một song ánh. Vi phân của nó khả nghịch theo @eq:rigb-euler-omega bên dưới: ba cột các hệ số của $\varphi', \theta', \psi'$ có định thức $-\sin\theta \ne 0$. Theo định lý hàm ngược, ánh xạ ngược cũng trơn.
:::

::: lean prop:rigb-euler-chart
:::

Tại $\theta = 0$ phép quay là $R(\mathbf{e}_3, \varphi + \psi)$, và chỉ tổng của hai góc được xác định. Tại $\theta = \pi$ chỉ $\varphi - \psi$ được xác định. Một vật có trục thứ ba đi qua gần phương thẳng đứng có một chuyển động trơn với các góc $\varphi$ và $\psi$ thay đổi nhanh. Đây là một khiếm khuyết của các tọa độ, không phải của vật.

::: check chk:rigb-opening
1. Một thanh mỏng có thể quay quanh một đầu của nó theo mọi hướng. Không gian cấu hình của nó là gì?
2. Tại một vị trí, hệ quy chiếu gắn với vật là $R\mathbf{e}_1 = \mathbf{e}_2$, $R\mathbf{e}_2 = -\mathbf{e}_1$, $R\mathbf{e}_3 = \mathbf{e}_3$. Điểm $\mathbf{b} = (1, 0, 2)$ của vật có các thành phần nào trong không gian? Vectơ không gian $\mathbf{e}_1$ có các thành phần nào trong vật?
3. Hãy tìm $\theta$ và mọi cặp $(\varphi, \psi)$ cho phép quay của câu hỏi 2.
:::
