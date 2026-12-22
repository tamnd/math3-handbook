---
title: Hàm gamma
source: content/N5-complex-analysis/12-gamma-zeta/04-gz-gamma.md
source_hash: "d682aea7"
translator: agent
reviewed_by: ""
---

N1 định nghĩa [[gamma-function|hàm gamma]] với $x > 0$ thực bằng tích phân Euler (@def:gamma-function) và chứng minh $\Gamma(n + 1) = n!$ (@prop:gamma-factorial). Mục này xét các đối số phức và thác triển $\Gamma$ lên toàn mặt phẳng trừ các số nguyên $n \le 0$.

## Tích phân Euler với đối số phức

Với $t > 0$ và $z \in \mathbb{C}$ đặt $t^{z - 1} = e^{(z - 1) \ln t}$. Khi đó $|t^{z - 1}| = t^{x - 1}$ với $x = \operatorname{Re} z$. Vậy với $\operatorname{Re} z > 0$ [[improper-integral|tích phân suy rộng]]
$$ \Gamma(z) = \int_0^\infty t^{z - 1} e^{-t} \, dt $$ {#eq:gz-euler-integral}
hội tụ tuyệt đối, và nó trùng với @def:gamma-function trên trục thực.

::: proposition prop:gz-gamma-holomorphic (Tích phân Euler là chỉnh hình)
Hàm $\Gamma$ của @eq:gz-euler-integral chỉnh hình trên nửa mặt phẳng $\operatorname{Re} z > 0$. Nó thỏa $\Gamma(z + 1) = z \Gamma(z)$ ở đó, và $\Gamma(\bar z) = \overline{\Gamma(z)}$.
:::

::: proof
Đặt $\Gamma_n(z) = \int_{1/n}^{n} t^{z - 1} e^{-t} \, dt$. Hàm dưới dấu tích phân liên tục theo $(t, z)$ và chỉnh hình theo $z$, nên $\Gamma_n$ là hàm nguyên theo @prop:cif-integral-holomorphic. Cố định $0 < a < b$. Trên dải $a \le \operatorname{Re} z \le b$,
$$ |\Gamma(z) - \Gamma_n(z)| \le \int_0^{1/n} t^{a - 1} \, dt + \int_n^\infty t^{b - 1} e^{-t} \, dt , $$
và cả hai tích phân dần tới $0$. Vậy $\Gamma_n \to \Gamma$ đều trên mỗi dải như vậy, và $\Gamma$ chỉnh hình theo @thm:cif-weierstrass. Tích phân từng phần trên $[\frac1n, n]$ cho
$$ \int_{1/n}^{n} t^{z} e^{-t} \, dt = \Big[ -t^{z} e^{-t} \Big]_{1/n}^{n} + z \int_{1/n}^{n} t^{z - 1} e^{-t} \, dt , $$
và các số hạng biên dần tới $0$ với $\operatorname{Re} z > 0$. Đây là $\Gamma(z + 1) = z \Gamma(z)$. Liên hợp của $t^{z - 1}$ là $t^{\bar z - 1}$, vì $\ln t$ thực, và điều này cho đồng nhất thức cuối.
:::

::: lean prop:gz-gamma-holomorphic
:::

Giá trị $\Gamma(\frac12)$ đến từ tích phân Gauss (@thm:gaussian-integral). Phép đổi biến $t = u^2$ cho
$$ \Gamma\big( \tfrac12 \big) = \int_0^\infty t^{-1/2} e^{-t} \, dt = 2 \int_0^\infty e^{-u^2} \, du = \sqrt\pi . $$ {#eq:gz-gamma-half}

## Thác triển

::: theorem thm:gz-gamma-continuation (Thác triển của hàm gamma)
Hàm $\Gamma$ có một thác triển duy nhất thành một hàm chỉnh hình trên $\mathbb{C} \setminus \{0, -1, -2, \dots\}$. Thác triển này thỏa $\Gamma(z + 1) = z \Gamma(z)$ với mọi $z$ trong tập này, và với mỗi số nguyên $n \ge 0$,
$$ \Gamma(z) = \frac{\Gamma(z + n + 1)}{z (z + 1) \cdots (z + n)} , \qquad \operatorname{Re} z > -n - 1 . $$ {#eq:gz-gamma-shift}
:::

::: proof
Với mỗi $n \ge 0$, vế phải của @eq:gz-gamma-shift chỉnh hình trên nửa mặt phẳng $\operatorname{Re} z > -n - 1$ trừ các điểm $0, -1, \dots, -n$. Theo $\Gamma(z + 1) = z \Gamma(z)$, áp dụng $n + 1$ lần, nó bằng $\Gamma$ trên $\operatorname{Re} z > 0$. Các công thức với $n$ và $n + 1$ trùng nhau trên miền chung, theo định lý đồng nhất, vì miền này liên thông và chứa nửa mặt phẳng phải. Vậy cùng nhau chúng xác định một hàm chỉnh hình trên $\mathbb{C} \setminus \{0, -1, -2, \dots\}$. Đồng nhất thức $\Gamma(z + 1) = z \Gamma(z)$ đúng trên nửa mặt phẳng phải, nên nó đúng trên toàn miền liên thông. Mọi thác triển khác trùng với thác triển này theo định lý đồng nhất.
:::

::: lean thm:gz-gamma-continuation
:::

Định lý dùng một phương trình hàm để vượt qua biên của nửa mặt phẳng. Bản thân tích phân phân kỳ với $\operatorname{Re} z \le 0$, nên nó không cho thông tin gì ở đó, nhưng phương trình thì có.

::: proposition prop:gz-gamma-residues (Các cực điểm của hàm gamma)
Mỗi điểm $-n$, với $n \ge 0$ nguyên, là một cực điểm đơn của $\Gamma$, với
$$ \operatorname{Res}(\Gamma, -n) = \frac{(-1)^n}{n!} . $$
Vậy $\Gamma$ là một [[meromorphic-function|hàm phân hình]] trên $\mathbb{C}$.
:::

::: proof
Theo @eq:gz-gamma-shift, $(z + n) \Gamma(z) = \frac{\Gamma(z + n + 1)}{z (z + 1) \cdots (z + n - 1)}$ gần $-n$. Vế phải chỉnh hình tại $-n$, với giá trị $\frac{\Gamma(1)}{(-n)(-n + 1) \cdots (-1)} = \frac{(-1)^n}{n!}$. Giá trị này khác $0$, nên cực điểm là đơn, và thặng dư suy ra từ @prop:res-simple-pole.
:::

::: lean prop:gz-gamma-residues
:::

## Hình ảnh của hàm gamma

@fig:gz-gamma-real cho thấy $\Gamma$ trên đường thẳng thực. Giữa hai cực điểm, dấu không đổi, và nó đổi luân phiên từ khoảng này sang khoảng tiếp theo, như @eq:gz-gamma-shift cho thấy. Các giá trị cực trị trở nên nhỏ khi $x \to -\infty$.

::: figure fig:gz-gamma-real {fig=n5-gz-gamma-real width=0.52}
Hàm gamma trên đường thẳng thực, với các cực điểm tại $0, -1, -2, -3, -4$ (nét đứt). Giữa hai cực điểm, đồ thị có một điểm cực trị: $(-0.504, -3.545)$, $(-1.573, 2.302)$, $(-2.611, -0.888)$ và $(-3.635, 0.245)$. Trên nửa trục dương, cực tiểu là $(1.462, 0.886)$.
:::

Trong mặt phẳng phức $|\Gamma|$ lớn gần các cực điểm và nhỏ ở xa trục thực. Theo @eq:gz-euler-integral, $|\Gamma(x + iy)| \le \Gamma(x)$ với $x > 0$. @fig:gz-gamma-modulus cho thấy các đường mức của $|\Gamma|$.

::: figure fig:gz-gamma-modulus {fig=n5-gz-gamma-modulus width=0.6}
Các đường mức $|\Gamma(z)| = c$ với $c = \frac12, 1, 2, 4$ trên hình chữ nhật $-4.5 \le \operatorname{Re} z \le 3.5$, $|\operatorname{Im} z| \le 2$. Đường $|\Gamma| = 1$ (màu nhấn) đi qua $1$ và $2$. Các chấm rỗng là các cực điểm $0, -1, -2, -3, -4$, mà các mức lớn bao quanh bằng các vòng nhỏ.
:::

::: check chk:gz-gamma
1. Tính $\Gamma(-\frac12)$ và $\Gamma(-\frac32)$ từ @eq:gz-gamma-half.
2. Tìm thặng dư của $\Gamma$ tại $-3$.
3. Chứng tỏ rằng $\Gamma(x) > 0$ với $x > 0$, và tìm dấu của $\Gamma$ trên $(-3, -2)$.
:::
