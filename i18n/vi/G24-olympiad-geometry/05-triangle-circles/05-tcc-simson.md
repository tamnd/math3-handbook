---
title: "Tam giác thùy túc và đường thẳng Simson"
source: content/G24-olympiad-geometry/05-triangle-circles/05-tcc-simson.md
source_hash: "ab1aa44e"
translator: agent
reviewed_by: ""
---

Từ một điểm $P$, hãy kẻ các đường vuông góc đến ba đường thẳng chứa cạnh. Chân của chúng tạo thành một tam giác, và các cạnh của tam giác này cho biết $P$ cách các đỉnh bao xa. Với một họ các điểm, tam giác bị suy biến: ba chân đường vuông góc nằm trên một đường thẳng. Các bài toán Olympic hay dùng đường thẳng này, và chứng minh của định lý về nó là một ví dụ mẫu về chuỗi góc định hướng với đủ mọi trường hợp.

## Tam giác thùy túc

::: definition def:tcc-pedal (Tam giác thùy túc) {lean="none: G24 không viết Lean; tam giác thùy túc là tam giác tạo bởi ba chân đường vuông góc"}
Cho $P$ là một điểm, và gọi $P_a$, $P_b$, $P_c$ lần lượt là chân các đường vuông góc kẻ từ $P$ đến các đường thẳng $BC$, $CA$, $AB$. Nếu ba chân này không thẳng hàng thì tam giác $P_a P_b P_c$ được gọi là **tam giác thùy túc** của $P$. Nếu chúng thẳng hàng, ta nói rằng tam giác thùy túc của $P$ *suy biến*.
:::

Nếu $P$ nằm trên một đường thẳng chứa cạnh thì chân đường vuông góc kẻ từ $P$ đến đường thẳng đó chính là $P$. Với $P = A$, ta có $P_b = P_c = A$, và hai chân trùng nhau.

::: proposition prop:tcc-pedal-sides (Các cạnh của tam giác thùy túc) {lean="none: G24 không viết Lean; chứng minh là một phép tính với tọa độ"}
Với mọi điểm $P$, ta có
$$ \lvert P_b P_c \rvert = \lvert PA \rvert \sin A , \qquad \lvert P_c P_a \rvert = \lvert PB \rvert \sin B , \qquad \lvert P_a P_b \rvert = \lvert PC \rvert \sin C . $$
Theo @thm:law-sines-circle, ta cũng có $\lvert P_b P_c \rvert = a \lvert PA \rvert / (2R)$, và với hai cạnh kia cũng vậy.
:::

::: proof
Lấy $A$ làm gốc tọa độ, $B$ nằm trên phần dương của trục $x$ và $C$ nằm phía trên trục này. Khi đó các vectơ đơn vị $\mathbf{u} = (1, 0)$ và $\mathbf{v} = (\cos A, \sin A)$ lần lượt có hướng của các tia $AB$ và $AC$. Gọi $P = (x, y)$, và trong chứng minh này viết $c = \cos A$ và $s = \sin A$. Theo @thm:dot-projection, các chân là $P_c = x \mathbf{u}$ và $P_b = t \mathbf{v}$ với $t = xc + ys$. Khi đó ta có
$$ \lvert P_b P_c \rvert^2 = t^2 - 2xtc + x^2 = x^2 c^2 + 2xycs + y^2 s^2 - 2x^2 c^2 - 2xycs + x^2 = s^2 (x^2 + y^2) . $$
Vậy $\lvert P_b P_c \rvert = \lvert PA \rvert \sin A$. Phép tính không dựa vào trường hợp nào của hình vẽ, nên nó đúng với mọi $P$, kể cả khi $P = A$ và khi $P$ nằm trên một đường thẳng chứa cạnh. Hai cạnh còn lại được suy ra theo cùng cách đó.
:::

@fig:tcc-pedal cho một cách nhìn thứ hai về chứng minh. Hai chân $P_b$ và $P_c$ nằm trên đường tròn đường kính $PA$, theo @cor:cir-semicircle (b). Vì vậy $P_b P_c$ là một dây cung của một đường tròn có đường kính bằng $\lvert PA \rvert$. Nếu $A$, $P_b$, $P_c$ là ba điểm khác nhau thì góc $P_b A P_c$ bằng $A$ hoặc $180^\circ - A$. Khi đó @thm:law-sines-circle trong đường tròn này cho độ dài $\lvert PA \rvert \sin A$.

::: figure fig:tcc-pedal {fig=g24-tcc-pedal width=0.5}
Tam giác thùy túc $P_a P_b P_c$ của một điểm $P$ nằm bên trong tam giác. Đường tròn nét đứt đường kính $PA$ đi qua $P_b$ và $P_c$.
:::

## Đường thẳng Simson

::: theorem thm:tcc-simson (Ba chân đường vuông góc thẳng hàng khi điểm nằm trên đường tròn ngoại tiếp) {lean="none: G24 không viết Lean; chứng minh là một chuỗi góc định hướng"}
Gọi $\Gamma$ là đường tròn ngoại tiếp của $ABC$. Với mọi điểm $P$, ba chân đường vuông góc $P_a$, $P_b$, $P_c$ thẳng hàng khi và chỉ khi $P$ nằm trên $\Gamma$.
:::

::: proof
*Trường hợp 1: $P$ là một đỉnh.* Khi đó hai chân trùng nhau, nên ba chân thẳng hàng, và $P$ nằm trên $\Gamma$.

*Trường hợp 2: $P$ nằm trên một đường thẳng chứa cạnh nhưng không phải là đỉnh,* chẳng hạn trên $BC$. Một đường thẳng cắt $\Gamma$ tại nhiều nhất hai điểm (@cor:cir-line-twice), nên $P$ không nằm trên $\Gamma$. Ta chỉ ra rằng ba chân không thẳng hàng. Ở đây $P_a = P$. Các chân $P_b$ và $P_c$ khác $P$, vì nếu không thì $P$ nằm trên hai đường thẳng chứa cạnh và là một đỉnh. Nếu $P_b = P_c$ thì điểm này là $A$, và $PA$ vuông góc với cả $CA$ và $AB$, điều này không thể xảy ra. Vậy $P$, $P_b$, $P_c$ là ba điểm khác nhau. Cùng với $A$, chúng nằm trên đường tròn đường kính $PA$ (@cor:cir-semicircle (b)). Theo @cor:cir-line-twice, chúng không thẳng hàng.

*Trường hợp 3: $P$ không nằm trên đường thẳng chứa cạnh nào.* Khi đó không chân nào là $P$. Ba chân khác nhau: nếu $P_a = P_b$ thì điểm này là đỉnh $C$, và $PC$ vuông góc với hai đường thẳng chứa cạnh, điều này không thể xảy ra. Ta khẳng định rằng
$$ \measuredangle(P_a P_b, P_a P) \equiv \measuredangle(CA, CP) . \qquad (1) $$
Nếu $P_a = C$ thì đường thẳng $P_a P_b$ là $CA$, và (1) là hiển nhiên. Nếu $P_b = C$ thì cả hai vế của (1) đều là $90^\circ$, vì $P_a P \perp BC$ và $CP \perp CA$. Trong các trường hợp còn lại, $P_a$ và $P_b$ cùng với $C$ và $P$ nằm trên đường tròn đường kính $PC$. Điểm $C$ không nằm trên đường thẳng $P P_b$, vì $P_b \ne C$. Điểm $P_a$ cũng không nằm trên đường thẳng đó, theo @cor:cir-line-twice cho đường tròn này. Khi đó @thm:dan-concyclic cho $\measuredangle P_b P_a P \equiv \measuredangle P_b C P$, tức là (1). Theo cùng cách đó, với $B$ thay cho $C$, ta được
$$ \measuredangle(P_a P_c, P_a P) \equiv \measuredangle(BA, BP) . \qquad (2) $$
Theo @cor:dan-collinear với đường thẳng $P_a P$, ba chân thẳng hàng khi và chỉ khi hai vế trái của (1) và (2) đồng dư với nhau. Điều này xảy ra khi và chỉ khi $\measuredangle ACP \equiv \measuredangle ABP$. Hai điểm $B$ và $C$ không nằm trên đường thẳng $AP$. Vì vậy theo @thm:dan-concyclic, điều này xảy ra khi và chỉ khi $A$, $P$, $B$, $C$ cùng nằm trên một đường tròn, tức là khi $P$ nằm trên $\Gamma$.
:::

Với một điểm $P$ của $\Gamma$ không phải là đỉnh, ta ở trong Trường hợp 3, và ba chân khác nhau cùng nằm trên một đường thẳng. Đường thẳng này được gọi là **đường thẳng Simson** của $P$. Với $P = A$, các chân là $A$, $A$ và chân đường cao kẻ từ $A$, và đường thẳng đi qua chúng là đường cao kẻ từ $A$.

Tên gọi này nhằm vinh danh Robert Simson, nhưng đường thẳng này xuất hiện lần đầu trong một bài báo của William Wallace năm 1799 [@oconnor2005wa].

## Đường thẳng Simson chia đôi $PH$

Trong @fig:tcc-simson, đường thẳng Simson của $P$ có vẻ cắt $PH$ tại trung điểm. Kết quả sau đây chứng minh điều đó.

::: figure fig:tcc-simson {fig=g24-tcc-simson width=0.55}
Đường thẳng Simson của một điểm $P$ trên đường tròn ngoại tiếp, với các chân $P_a$, $P_b$, $P_c$. Nó cắt đoạn thẳng nét đứt $PH$ tại trung điểm $X$ của đoạn này.
:::

::: proposition prop:tcc-simson-midpoint (Đường thẳng Simson và trực tâm) {lean="none: G24 không viết Lean; chứng minh là một chuỗi góc định hướng và một phép tính với trung điểm"}
Cho $P$ là một điểm của $\Gamma$ không phải là đỉnh. Khi đó đường thẳng Simson của $P$ đi qua trung điểm $X$ của $PH$.
:::

::: proof
Gọi $Q_a$ và $Q_b$ lần lượt là ảnh đối xứng của $P$ qua $BC$ và $CA$. Hai điểm này khác nhau, vì trung điểm của các đoạn thẳng nối chúng với $P$ là $P_a \ne P_b$. Gọi $H_a$ và $H_b$ lần lượt là ảnh đối xứng của $H$ qua $BC$ và $CA$. Chúng nằm trên $\Gamma$ theo @thm:cyq-reflect-orthocentre (a). Trước hết ta chỉ ra rằng $Q_a$, $Q_b$, $H$ thẳng hàng.

Nếu $P = H_a$ thì $Q_a = H$, và khẳng định là hiển nhiên; nếu $P = H_b$ thì cũng vậy. Trong các trường hợp còn lại, phép đối xứng qua $BC$ biến đường thẳng $PH_a$ thành đường thẳng $Q_a H$. Gọi $h$ là đường cao kẻ từ $A$; nó đi qua $H$ và $H_a$. Theo @prop:dan-reflection (b) và @prop:dan-laws, ta có
$$ \measuredangle(BC, Q_a H) \equiv \measuredangle(PH_a, BC) \equiv \measuredangle(PH_a, h) + 90^\circ . $$
Ta khẳng định rằng $\measuredangle(PH_a, h) \equiv \measuredangle PCA$. Nếu $H_a = C$ thì điều này là hiển nhiên. Nếu $H_a = A$ thì chân $D$ của $h$ là trung điểm của $AH$, nên $\overrightarrow{AD} = \tfrac12 \overrightarrow{AH} = \overrightarrow{OM_a}$ theo @prop:tcc-ah-om. Do đó $\overrightarrow{AO} = \overrightarrow{DM_a}$, và $AO \parallel BC$, nên $h \perp OA$. Theo @thm:cir-tangent-radius (a), $h$ là tiếp tuyến tại $A$, và khẳng định chính là @prop:dan-tangent. Trong các trường hợp còn lại, $h = AH_a$, và khẳng định chính là @thm:dan-concyclic cho $P$, $A$, $H_a$, $C$ trên $\Gamma$. Làm lại các bước này với phép đối xứng qua $CA$, ta được $\measuredangle(CA, Q_b H) \equiv \measuredangle PCB + 90^\circ$. Bây giờ ta có
$$ \measuredangle(Q_a H, Q_b H) \equiv \measuredangle(Q_a H, BC) + \measuredangle(BC, CA) + \measuredangle(CA, Q_b H) \equiv - \measuredangle PCA + \measuredangle BCA + \measuredangle PCB \equiv 0 , $$
vì $\measuredangle PCB + \measuredangle BCA \equiv \measuredangle PCA$. Hai đường thẳng $Q_a H$ và $Q_b H$ có điểm chung $H$, nên chúng trùng nhau, và $Q_a$, $Q_b$, $H$ thẳng hàng.

Vậy $\mathbf{h} = \mathbf{q}_a + t (\mathbf{q}_b - \mathbf{q}_a)$ với một số $t$ nào đó. Theo @prop:midpoint-vector, $\mathbf{p}_a = \tfrac12 (\mathbf{p} + \mathbf{q}_a)$, $\mathbf{p}_b = \tfrac12 (\mathbf{p} + \mathbf{q}_b)$ và $\mathbf{x} = \tfrac12 (\mathbf{p} + \mathbf{h})$. Khi đó $\mathbf{x} = \mathbf{p}_a + t (\mathbf{p}_b - \mathbf{p}_a)$, nên $X$ nằm trên đường thẳng $P_a P_b$.
:::

Trong @fig:tcc-simson, $X$ là điểm mà đường thẳng được vẽ bằng màu cắt $PH$. Theo @ex:tcc-half-way, điểm $X$ cũng nằm trên đường tròn chín điểm. Tại một đỉnh, mệnh đề vẫn đúng: với $P = A$, trung điểm của $AH$ là $A_1$, và nó nằm trên đường cao kẻ từ $A$.

::: check chk:tcc-simson
1. Cho $ABC$ là một tam giác vuông tại $C$, và $P$ là điểm xuyên tâm đối của $C$ trên $\Gamma$. Tìm các chân $P_a$, $P_b$ và đường thẳng Simson.
2. Cho một tam giác có $R = 5$ và $a = 6$, và một điểm $P$ có $\lvert PA \rvert = 4$. Tìm $\lvert P_b P_c \rvert$.
3. Vì sao Trường hợp 2 trong chứng minh của @thm:tcc-simson cần một lập luận riêng?
:::
