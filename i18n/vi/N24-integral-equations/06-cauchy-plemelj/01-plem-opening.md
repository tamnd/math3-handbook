---
title: "Bước nhảy của một lôgarit"
source: content/N24-integral-equations/06-cauchy-plemelj/01-plem-opening.md
source_hash: "41e76232"
translator: agent
reviewed_by: ""
---

Lấy đoạn thẳng từ $-1$ đến 1 trên trục thực và một điểm $z$ không nằm trên đoạn này. Hàm $\tau \mapsto \frac{1}{\tau - z}$ liên tục trên đoạn thẳng, nên tích phân
$$ \Phi(z) = \frac{1}{2\pi i} \int_{-1}^1 \frac{d\tau}{\tau - z} $$ {#eq:plem-segment}
tồn tại. Theo @prop:cif-integral-holomorphic, tích phân này là một hàm chỉnh hình của $z$ ở ngoài đoạn thẳng. Điều gì xảy ra khi $z$ đến gần một điểm $x$ bên trong đoạn thẳng?

Ta có thể tính tích phân này. Cho $z = x + iy$ với $y \ne 0$. Với $\tau$ thực, số $\tau - z$ luôn ở trong cùng một nửa mặt phẳng, nên lôgarit chính của $\tau - z$ là một nguyên hàm. Do đó
$$ \Phi(z) = \frac{1}{2\pi i} \big( \operatorname{Log}(1 - z) - \operatorname{Log}(-1 - z) \big) = \frac{1}{2\pi i} \log \frac{z - 1}{z + 1} . $$ {#eq:plem-log}
Lôgarit ở vế phải là lôgarit tiến tới 0 khi $z \to \infty$. Phần ảo của lôgarit này là góc nhìn đoạn thẳng từ điểm $z$, có kèm dấu. Góc này dương khi $z$ ở phía trên đoạn thẳng và âm khi $z$ ở phía dưới (@fig:plem-cut).

::: example ex:plem-log (Phía trên và phía dưới đoạn thẳng)
Cho $x = 0.5$ và $z = x \pm i\varepsilon$. Công thức @eq:plem-log cho các số trong bảng sau, và một chương trình tính tích phân @eq:plem-segment cũng cho các số ấy.

| $\varepsilon$ | $\Phi(x + i\varepsilon)$ | $\Phi(x - i\varepsilon)$ | hiệu |
| --- | --- | --- | --- |
| 0.1 | $0.45799 + 0.17208 i$ | $-0.45799 + 0.17208 i$ | 0.91598 |
| 0.01 | $0.49576 + 0.17482 i$ | $-0.49576 + 0.17482 i$ | 0.99151 |
| 0.001 | $0.49958 + 0.17485 i$ | $-0.49958 + 0.17485 i$ | 0.99915 |

Cả hai cột đều có giới hạn, và hai giới hạn này khác nhau. Khi $\varepsilon \to 0$, góc nhìn đoạn thẳng từ điểm $x + i\varepsilon$ tiến tới $\pi$. Môđun của $\frac{z - 1}{z + 1}$ tiến tới $\frac{1 - x}{1 + x}$. Vậy các giới hạn là
$$ \Phi^+(x) = \frac12 + \frac{1}{2\pi i} \log \frac{1 - x}{1 + x} , \qquad \Phi^-(x) = -\frac12 + \frac{1}{2\pi i} \log \frac{1 - x}{1 + x} . $$ {#eq:plem-log-limits}
Với $x = 0.5$, đó là các số $\pm 0.5 + 0.17485 i$.
:::

::: figure fig:plem-cut {fig=n24-plem-cut width=0.72}
Bên trái: acgumen của $\frac{z - 1}{z + 1}$ với $z = 0.5 + iy$ và $-2 \le y \le 2$. Acgumen này có bước nhảy $2\pi$ tại chỗ đường thẳng ấy cắt đoạn thẳng. Bên phải: góc nhìn đoạn thẳng từ điểm $z$.
:::

Hiệu của hai giới hạn bằng 1. Đây là giá trị của mật độ: trong @eq:plem-segment, hàm hằng 1 đứng trước $\frac{1}{\tau - z}$. Ta sẽ thấy rằng một mật độ $\varphi$ cho bước nhảy $\varphi(x)$.

Trung bình của hai giới hạn là gì? Đó là $\frac{1}{2\pi i} \log \frac{1 - x}{1 + x}$. Ta muốn nói rằng đây là giá trị của @eq:plem-segment với $z = x$. Nhưng $\int_{-1}^1 \frac{d\tau}{\tau - x}$ không hội tụ: ở gần $x$, hàm dưới dấu tích phân có dáng điệu như $\frac1u$ ở cả hai phía. Tuy nhiên, nếu ta bỏ đi khoảng từ $x - \varepsilon$ đến $x + \varepsilon$, thì hai phần có môđun lớn triệt tiêu nhau, và
$$ \int_{-1}^{x - \varepsilon} \frac{d\tau}{\tau - x} + \int_{x + \varepsilon}^1 \frac{d\tau}{\tau - x} = \log \frac{\varepsilon}{1 + x} + \log \frac{1 - x}{\varepsilon} = \log \frac{1 - x}{1 + x} $$ {#eq:plem-log-principal}
với mỗi $\varepsilon$ nhỏ. Đây là [[cauchy-principal-value|giá trị chính]] của @def:res-principal-value, và ta viết $\operatorname{PV} \int$ cho giá trị này. Với $x = 0.5$, giá trị chính là $-\log 3 = -1.0986$.

::: pitfall pit:plem-unequal (Phải cắt hai phía bằng nhau)
Bỏ đi khoảng từ $x - \varepsilon$ đến $x + 2\varepsilon$ thay cho khoảng đối xứng. Khi đó @eq:plem-log-principal có số hạng thêm $-\log 2$, và kết quả với $x = 0.5$ là $-1.7918$. Điều này xảy ra với mọi $\varepsilon$. Vậy một giá trị chính không chỉ là một tích phân: cách ta cắt là một phần của định nghĩa.
:::

Với các ký hiệu của chương này, và với $\varphi = 1$ trên đoạn thẳng, ta đã tìm được
$$ \Phi^\pm(x) = \pm \frac12 \varphi(x) + \frac{1}{2\pi i} \operatorname{PV} \int_{-1}^1 \frac{\varphi(\tau)}{\tau - x} \, d\tau . $$
Đây là các công thức của Sokhotski và Plemelj. Chương này chứng minh chúng cho các hàm $\varphi$ trên một đường cong kín và rút ra các kết luận từ đó. Trước hết, ta phải nói rõ những hàm $\varphi$ nào được phép. Tính liên tục là không đủ, như @exr:plem-not-continuous sẽ chỉ ra.

::: check chk:plem-opening
1. Tính $\Phi^+(0)$ và $\Phi^-(0)$ đối với tích phân @eq:plem-segment.
2. Các giới hạn của $\Phi(x + i\varepsilon)$ và $\Phi(x - i\varepsilon)$ là gì với một số thực $x > 1$?
3. Thay $d\tau$ trong @eq:plem-segment bằng $3 \, d\tau$. Khi đó bước nhảy bằng bao nhiêu?
:::
