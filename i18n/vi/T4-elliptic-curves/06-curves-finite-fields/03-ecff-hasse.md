---
title: Chặn Hasse
source: content/T4-elliptic-curves/06-curves-finite-fields/03-ecff-hasse.md
source_hash: "1f17349c"
translator: agent
reviewed_by: ""
---

Kế hoạch chứng minh rất ngắn. Số điểm $\#E(\mathbb{F}_q)$ là cỡ của hạt nhân của $\varphi - 1$. Cỡ đó bằng bậc của $\varphi - 1$, một con số gắn với mỗi tự đồng cấu. Bậc hành xử như bình phương của một độ dài, nên một bất đẳng thức Cauchy-Schwarz chặn $\deg(\varphi - 1)$ theo $\deg \varphi = q$ và $\deg 1 = 1$.

## Bậc của một tự đồng cấu

Cho $\psi \neq 0$ là một tự đồng cấu của $E$. Vì $\psi(-P) = -\psi(P)$, và $P$ cùng $-P$ là hai điểm duy nhất có tọa độ thứ nhất $x(P)$, giá trị $x(\psi(P))$ chỉ phụ thuộc vào $x(P)$. Chương 9 chứng minh rằng nó là một hàm hữu tỉ của $x(P)$.

::: definition def:ecff-degree (Bậc và tính tách được)
Cho $\psi \neq 0$ là một tự đồng cấu của $E$, và cho $r = u/v$, với $u, v \in \overline{\mathbb{F}}_q[x]$ nguyên tố cùng nhau, là hàm hữu tỉ thỏa mãn $x(\psi(P)) = r(x(P))$ mỗi khi $P$ và $\psi(P)$ khác $O$. *Bậc* của $\psi$ là $\deg \psi = \max(\deg u, \deg v)$. Tự đồng cấu $\psi$ là *tách được* khi đạo hàm $r'$ khác không. Ta đặt $\deg 0 = 0$. Các khái niệm này trùng với bậc $[\overline{\mathbb{F}}_q(E) : \psi^*\overline{\mathbb{F}}_q(E)]$ và tính tách được của mở rộng đó, được dùng trong [@silverman2009, Section III.4].
:::

Với $\varphi$, hàm này là $r = x^q$, nên $\deg \varphi = q$, và $r' = qx^{q-1} = 0$: Frobenius không tách được. Với $y^2 = x^3 + ax + b$, công thức nhân đôi của @prop:glaw-formulas cho
$$ x(2P) = \frac{x^4 - 2ax^2 - 8bx + a^2}{4(x^3 + ax + b)} , $$
nên $\deg 2 = 4$ khi $p \ge 5$. Ta tạm thừa nhận các sự kiện sau.

::: proposition prop:ecff-degree (Các sự kiện về bậc)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ và $\psi$, $\chi$ là các tự đồng cấu của $E$.

(a) $\deg(\psi\chi) = \deg \psi \cdot \deg \chi$, $\deg m = m^2$ với $m \in \mathbb{Z}$, $\deg \varphi = q$, và $\deg \psi \ge 1$ khi $\psi \neq 0$.

(b) Nếu $\psi \neq 0$, hạt nhân của nó có nhiều nhất $\deg \psi$ điểm, với dấu bằng khi $\psi$ tách được. Với các số nguyên $r$ và $s$ mà $p \nmid r$, tự đồng cấu $r + s\varphi$ tách được.

(c) Có một tự đồng cấu $\hat{\psi}$, đối ngẫu của $\psi$, với $\hat{\psi}\psi = \psi\hat{\psi} = \deg \psi$. Hơn nữa $\widehat{\psi + \chi} = \hat{\psi} + \hat{\chi}$, $\widehat{\psi\chi} = \hat{\chi}\hat{\psi}$ và $\hat{m} = m$ với $m \in \mathbb{Z}$.

(d) Nếu $p \nmid n$ thì $E[n] \cong \mathbb{Z}/n \times \mathbb{Z}/n$. Nhóm $E[p]$ hoặc tầm thường hoặc là nhóm cyclic cấp $p$.
:::

::: proof
Chương 9 chứng minh các sự kiện này từ ba kết quả được trích dẫn: đối ngẫu của một đẳng giống không tách được, quy tắc tổng $\widehat{\psi + \chi} = \hat{\psi} + \hat{\chi}$, và tác động của một tổng lên vi phân bất biến. Xem [@silverman2009, Sections III.4 to III.6] cho (a), (c) và (d), và [@silverman2009, Section III.5] cho tính tách được của $r + s\varphi$ trong (b).
:::

## Bậc như một dạng toàn phương

::: lemma lem:ecff-quadratic (Bậc là một dạng toàn phương xác định dương)
Với các tự đồng cấu $\psi$ và $\chi$, đặt $B(\psi, \chi) = \deg(\psi + \chi) - \deg \psi - \deg \chi$. Khi đó $B(\psi, \chi) = \hat{\psi}\chi + \hat{\chi}\psi$ như một số nguyên, $B$ đối xứng và song tuyến tính, và
$$ B(\psi, \chi)^2 \le 4 \deg \psi \deg \chi . $$ {#eq:ecff-cauchy-schwarz}
:::

::: proof
Theo @prop:ecff-degree (c),
$$ \deg(\psi + \chi) = (\hat{\psi} + \hat{\chi})(\psi + \chi) = \hat{\psi}\psi + \hat{\psi}\chi + \hat{\chi}\psi + \hat{\chi}\chi = \deg \psi + \hat{\psi}\chi + \hat{\chi}\psi + \deg \chi . $$
Bước ở giữa dùng tính phân phối của phép hợp thành đối với phép cộng: $\alpha(\beta + \gamma) = \alpha\beta + \alpha\gamma$ vì $\alpha$ là một đồng cấu, và $(\beta + \gamma)\alpha = \beta\alpha + \gamma\alpha$ theo định nghĩa của tổng. Vậy $B(\psi, \chi) = \hat{\psi}\chi + \hat{\chi}\psi$. Ba số hạng còn lại là các số nguyên, nên tự đồng cấu này cũng là một số nguyên. Công thức đối xứng theo $\psi$ và $\chi$, và tuyến tính theo $\chi$, vì $\widehat{\chi_1 + \chi_2} = \hat{\chi}_1 + \hat{\chi}_2$. Do đó $B$ song tuyến tính.

Với các số nguyên $r$ và $s$, tính song tuyến tính và $B(\psi, \psi) = \deg(2\psi) - 2\deg \psi = 2\deg \psi$ cho
$$ 0 \le \deg(r\psi - s\chi) = r^2 \deg \psi - rs\,B(\psi, \chi) + s^2 \deg \chi . $$
Dạng toàn phương $g(r, s)$ ở vế phải không âm trên $\mathbb{Z}^2$. Vì $g(r/t, s/t) = g(r, s)/t^2$, nó không âm trên $\mathbb{Q}^2$, và do tính liên tục, trên $\mathbb{R}^2$. Nếu $\deg \psi = 0$ thì $\psi = 0$ và cả hai vế của @eq:ecff-cauchy-schwarz đều bằng không. Trong trường hợp còn lại, đặt $s = 1$: đa thức $g(r, 1)$ theo $r$ không có hai nghiệm thực phân biệt, nên biệt thức $B(\psi, \chi)^2 - 4\deg \psi \deg \chi$ của nó không vượt quá 0.
:::

## Chặn

::: theorem thm:ecff-hasse (Chặn Hasse)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$. Khi đó
$$ |q + 1 - \#E(\mathbb{F}_q)| \le 2\sqrt{q} . $$
:::

::: proof
Theo @prop:ecff-frobenius-hom (c), $E(\mathbb{F}_q)$ là hạt nhân của $\varphi - 1$. Vì $\varphi \neq 1$ (nó di chuyển các điểm nằm ngoài $E(\mathbb{F}_q)$), @prop:ecff-degree (b) với $r = -1$ và $s = 1$ cho thấy tự đồng cấu $\varphi - 1$ tách được. Vậy $\#E(\mathbb{F}_q) = \deg(\varphi - 1)$. Theo định nghĩa của $B$, tính song tuyến tính và @prop:ecff-degree (a),
$$ \deg(\varphi - 1) = \deg \varphi + \deg(-1) + B(\varphi, -1) = q + 1 - B(\varphi, 1) . $$
Do đó $a = q + 1 - \#E(\mathbb{F}_q) = B(\varphi, 1)$. Bây giờ @eq:ecff-cauchy-schwarz với $\psi = \varphi$ và $\chi = 1$ cho $a^2 \le 4q \cdot 1$.
:::

Đây là **chặn Hasse**. Với $q = p$ nguyên tố, bất đẳng thức là chặt, vì $a^2 = 4p$ sẽ khiến $4p$ là một số chính phương. Với $q = p^2$, dấu bằng có thể xảy ra. Đường cong $y^2 = x^3 - x$ có 16 điểm trên $\mathbb{F}_9$, nên $a = 10 - 16 = -6 = -2\sqrt{9}$.

Chứng minh này cũng cho biết $a$ là gì. Vì $a = B(\varphi, 1)$, công thức của @lem:ecff-quadratic cho bổ đề tiếp theo.

::: lemma lem:ecff-char-poly (Đa thức của Frobenius)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$ với vết $a$. Khi đó $\varphi + \hat{\varphi} = a$ và
$$ \varphi^2 - a\varphi + q = 0 $$ {#eq:ecff-char-poly}
như các tự đồng cấu. Với các số nguyên $r$ và $s$, $\deg(r + s\varphi) = r^2 + ars + qs^2$.
:::

::: proof
Theo @lem:ecff-quadratic, $a = B(\varphi, 1) = \hat{\varphi} \cdot 1 + \hat{1} \cdot \varphi = \hat{\varphi} + \varphi$. Nhân $\hat{\varphi} = a - \varphi$ bên phải với $\varphi$. Vì $\hat{\varphi}\varphi = \deg \varphi = q$, ta được $q = a\varphi - \varphi^2$. Với khẳng định cuối, tính song tuyến tính cho $\deg(r + s\varphi) = r^2 \deg 1 + rs\,B(1, \varphi) + s^2 \deg \varphi = r^2 + ars + qs^2$.
:::

Với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, hệ thức này là $\varphi^2 + 3\varphi + 5 = 0$. Trên điểm $(0, 1)$: $\varphi(0, 1) = (0, 1)$, nên vế trái là $(1 + 3 + 5)(0, 1) = 9(0, 1) = O$, vì nhóm có cấp 9.

## Phân bố của các sai số

Chặn Hasse đặt $a_p/(2\sqrt{p})$ vào $[-1, 1]$, nên $a_p = 2\sqrt{p}\cos\theta_p$ với một góc $\theta_p \in [0, \pi]$. Khoảng năm 1963, Mikio Sato và John Tate đưa ra giả thuyết về cách các góc này phân bố. Với một đường cong trên $\mathbb{Q}$ không có nhân phức, các giá trị $\cos\theta_p$ phải có mật độ $\tfrac{2}{\pi}\sqrt{1 - t^2}$ trên $[-1, 1]$. Đây là định lý Sato-Tate. Chứng minh của nó được hoàn tất năm 2011 bởi Barnet-Lamb, Geraghty, Harris và Taylor, sau công trình của Clozel, Harris, Shepherd-Barron và Taylor. Đường cong $y^2 + y = x^3 - x$ không có nhân phức, và @fig:ecff-sato-tate so sánh các giá trị của nó với nửa đường tròn.

::: figure fig:ecff-sato-tate {fig=t4-ecff-sato-tate width=0.85}
Biểu đồ tần suất của 1228 giá trị $a_p/(2\sqrt{p})$ trong @fig:ecff-counts, chia thành mười khoảng độ rộng $0.2$ và chuẩn hóa để có diện tích 1, đặt cạnh mật độ nửa đường tròn $\tfrac{2}{\pi}\sqrt{1 - t^2}$.
:::

::: check chk:ecff-hasse
1. Theo chặn Hasse, những số nguyên nào có thể là $\#E(\mathbb{F}_7)$?
2. Tính $\deg(1 + \varphi)$ cho một đường cong trên $\mathbb{F}_q$ có vết $a$, và so sánh nó với $\#E(\mathbb{F}_q)$.
3. Với $y^2 = x^3 - x$ trên $\mathbb{F}_7$, viết hệ thức @eq:ecff-char-poly.
:::
