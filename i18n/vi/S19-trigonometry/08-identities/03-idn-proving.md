---
title: "Chứng minh hằng đẳng thức"
source: content/S19-trigonometry/08-identities/03-idn-proving.md
source_hash: "39b9f04f"
translator: agent
reviewed_by: ""
---

Ở S11, một hằng đẳng thức là một phương trình mà mọi số đều thỏa mãn, chẳng hạn $2(x + 3) = 2x + 6$. Các phương trình chứa tang hoặc chứa phân thức gặp một vấn đề: có những số không thuộc tập xác định của chúng. Trong mục này, ta làm rõ ý nghĩa của một đẳng thức lượng giác, và ta xem cách chứng minh một đẳng thức như vậy và cách chỉ ra rằng một phương trình không phải là đẳng thức như vậy.

## Hằng đẳng thức là gì

::: definition def:idn-identity (Đẳng thức lượng giác)
Xét một phương trình giữa hai biểu thức theo một biến $x$, được xây dựng từ sin, côsin, tang và các phép toán của đại số. Nó là một **đẳng thức lượng giác** nếu nó đúng với mọi số thực $x$ mà tại đó cả hai vế đều xác định.
:::

Vậy $\sin^2 x + \cos^2 x = 1$ là một đẳng thức lượng giác, và cả hai vế đều xác định với mọi $x$. Phương trình $1 + \tan^2 x = \frac{1}{\cos^2 x}$ cũng là một đẳng thức lượng giác. Cả hai vế xác định đúng khi $\cos x \ne 0$, và khi đó nó đúng theo @cor:idn-tangent. Khi viết một hằng đẳng thức, ta thường thêm tập xác định của nó: “với mọi $x$ thỏa mãn $\cos x \ne 0$”.

Một phương trình không phải là hằng đẳng thức nếu có một số $x$ mà tại đó cả hai vế đều xác định và khác nhau. Một số như vậy là một phản ví dụ. Một phản ví dụ là đủ để bác bỏ một phương trình.

::: example ex:idn-not (Không phải hằng đẳng thức)
$\sin 2x = 2\sin x$ có phải là một hằng đẳng thức không?

Tại $x = \frac{\pi}{2}$, vế trái là $\sin\pi = 0$ và vế phải là $2\sin\frac{\pi}{2} = 2$. Vậy nó không phải là hằng đẳng thức. @fig:idn-sample vẽ hai đồ thị. Chúng gặp nhau tại 0, $\pi$ và $2\pi$, nên một phép kiểm tra tại ba số này sẽ không tìm thấy sự khác biệt nào.
:::

::: figure fig:idn-sample {fig=s19-idn-sample width=0.7}
Đồ thị của $y = \sin 2x$ (nét liền) và $y = 2\sin x$ (nét đứt). Chúng trùng nhau tại $0$, $\pi$ và $2\pi$, và khác nhau tại mọi điểm khác trong $(0, 2\pi)$.
:::

Kiểm tra bằng máy tính tại một vài số có thể cho thấy một phương trình là sai. Nó không bao giờ cho thấy được một phương trình là hằng đẳng thức, vì có vô số số cần kiểm tra. Nhưng một phép kiểm tra có ích trước khi bạn bắt đầu chứng minh: nếu phương trình sai tại $x = 1$ thì không có gì để chứng minh.

## Cách chứng minh một hằng đẳng thức

Một chứng minh của một hằng đẳng thức là một chuỗi các biểu thức bằng nhau đi từ vế này sang vế kia. Mỗi bước dùng đại số hoặc một hằng đẳng thức mà ta đã biết, chẳng hạn @eq:idn-pythagorean hoặc một quy tắc của @prop:rad-symmetry. Có ba cách làm thường gặp:

1. xuất phát từ vế phức tạp hơn và biến đổi nó, từng bước, thành vế kia;
2. biến đổi riêng từng vế thành cùng một biểu thức thứ ba;
3. chứng tỏ rằng hiệu của hai vế bằng 0.

Ở mỗi bước, hãy nói rõ bạn dùng quy tắc nào. Hãy quy đồng mẫu các phân thức, và thay $\tan x$ bằng $\frac{\sin x}{\cos x}$ khi bạn không thấy cách nào khác.

::: example ex:idn-square (Biến đổi vế này thành vế kia)
Chứng minh rằng $(\sin x + \cos x)^2 = 1 + 2\sin x\cos x$ với mọi $x$.

Xuất phát từ vế trái và dùng bình phương của một tổng @thm:sp-square-sum:
$$ (\sin x + \cos x)^2 = \sin^2 x + 2\sin x\cos x + \cos^2 x = 1 + 2\sin x\cos x . $$
Bước cuối là @eq:idn-pythagorean.
:::

::: example ex:idn-fourth-power (Một hiệu hai bình phương)
Chứng minh rằng $\sin^4 x - \cos^4 x = \sin^2 x - \cos^2 x$ với mọi $x$.

Theo hiệu hai bình phương, vế trái bằng
$$ (\sin^2 x - \cos^2 x)(\sin^2 x + \cos^2 x) = (\sin^2 x - \cos^2 x) \cdot 1 . $$
:::

::: example ex:idn-fraction (Phân thức và tập xác định của chúng)
Chứng minh rằng
$$ \frac{1 - \cos x}{\sin x} = \frac{\sin x}{1 + \cos x} $$
với mọi $x$ thỏa mãn $\sin x \ne 0$.

Trước hết là tập xác định. Vế trái cần $\sin x \ne 0$. Vế phải cần $\cos x \ne -1$. Nếu $\sin x \ne 0$ thì $\cos^2 x = 1 - \sin^2 x < 1$, nên $\cos x \ne -1$. Do đó cả hai vế xác định đúng khi $\sin x \ne 0$. Với những $x$ như vậy, nhân vế trái với $\frac{1 + \cos x}{1 + \cos x}$, vốn bằng 1:
$$ \frac{1 - \cos x}{\sin x} = \frac{(1 - \cos x)(1 + \cos x)}{\sin x\,(1 + \cos x)} = \frac{\sin^2 x}{\sin x\,(1 + \cos x)} = \frac{\sin x}{1 + \cos x} . $$
Bước ở giữa là dạng thứ ba của hằng đẳng thức Pythagore. Bước cuối chia cho $\sin x \ne 0$.
:::

::: example ex:idn-tan-sum (Với tang)
Chứng minh rằng $\tan x + \frac{1}{\tan x} = \frac{1}{\sin x\cos x}$ với mọi $x$ thỏa mãn $\sin x \ne 0$ và $\cos x \ne 0$.

Thay tang và quy đồng mẫu:
$$ \frac{\sin x}{\cos x} + \frac{\cos x}{\sin x} = \frac{\sin^2 x + \cos^2 x}{\sin x\cos x} = \frac{1}{\sin x\cos x} . $$
:::

::: pitfall pit:idn-backwards (Đừng xuất phát từ điều cần chứng minh)
Một chứng minh sai của $\sin x = \sqrt{1 - \cos^2 x}$: bình phương hai vế, được $\sin^2 x = 1 - \cos^2 x$, điều này đúng, nên khẳng định là đúng. Nhưng khẳng định sai tại $x = -\frac{\pi}{2}$, nơi vế trái bằng $-1$ và vế phải bằng 1. Phép bình phương không đảo ngược được, và một chuỗi kết thúc ở một mệnh đề đúng không chứng minh được gì về điểm xuất phát của nó. Hãy xuất phát từ một vế, và kết thúc ở vế kia.
:::

::: check chk:idn-proving
1. $\cos(x + \pi) = \cos x + 1$ có phải là một hằng đẳng thức không? Hãy tìm một phản ví dụ hoặc chứng minh nó.
2. Chứng minh rằng $\cos^2 x - \sin^2 x = 1 - 2\sin^2 x$ với mọi $x$.
3. Tập xác định của hằng đẳng thức $\frac{\sin x}{\tan x} = \cos x$ là gì?
:::
