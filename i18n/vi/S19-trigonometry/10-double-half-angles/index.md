---
title: "Góc nhân đôi và góc chia đôi"
source: content/S19-trigonometry/10-double-half-angles/index.md
source_hash: "1f80dcf2"
translator: agent
reviewed_by: ""
---

Ta biết rằng $\sin 30^\circ = \frac12$. Vậy $\sin 60^\circ$ có gấp đôi giá trị đó không? Gấp đôi $\frac12$ là 1, nhưng $\sin 60^\circ = \frac{\sqrt3}{2} \approx 0.866$. Vậy nhân đôi góc không nhân đôi sin. @fig:afm-opening của Chương 9 cho thấy điều tương tự với tổng của hai góc khác nhau. @fig:dha-opening vẽ một tam giác cho ta quy tắc đúng với góc nhân đôi.

::: figure fig:dha-opening {fig=s19-dha-opening width=0.7}
Tam giác $OAB$ có hai cạnh dài 1 và góc $2a$ xen giữa chúng. Đường thẳng $OM$ nối $O$ với trung điểm của $AB$ chia đôi góc đó, nên $OM = \cos a$ và $AM = \sin a$. Chiều cao từ $B$ xuống $OA$ là $\sin 2a$.
:::

Diện tích của tam giác $OAB$ bằng một nửa đáy $OA = 1$ nhân với chiều cao $\sin 2a$. Đường thẳng $OM$ cũng chia tam giác thành hai tam giác vuông, mỗi tam giác có các cạnh góc vuông $\cos a$ và $\sin a$. Vậy diện tích cũng bằng $2 \cdot \frac12 \sin a \cos a$. Hai diện tích bằng nhau, nên $\sin 2a = 2\sin a \cos a$. Thừa số $\cos a$ nhỏ hơn 1, và đó là lý do $\sin 2a$ nhỏ hơn $2\sin a$.

Trong chương này, ta rút ra quy tắc này và các quy tắc đi kèm từ công thức cộng của Chương 9, cho mọi góc. Sau đó ta đảo ngược chúng và tìm sin và côsin của một nửa góc. Chương 2 đã tìm các giá trị chính xác như $\cos 15^\circ$ và $\cos 36^\circ$ bằng những tam giác khéo léo. Ở đây, cùng các giá trị đó đến từ công thức, không cần hình vẽ, và ta tìm mọi tam giác vuông có các cạnh là số tự nhiên.

::: note {for=teachers}
Mục 1 đặt $b = a$ trong công thức cộng. Mục 2 đọc ngược công thức của $\cos 2a$: trước hết là công thức hạ bậc, sau đó là công thức góc chia đôi cùng với câu hỏi về dấu. Mục 3 đưa ra công thức nhân ba và dùng chúng để tính $\cos 36^\circ$, giá trị mà Chương 2 đã tìm từ tam giác vàng; hãy cho cả lớp so sánh hai chứng minh. Mục 4 viết sin và côsin dưới dạng phân thức theo $t = \tan\frac{x}{2}$ và tìm mọi điểm của đường tròn đơn vị có tọa độ hữu tỉ. Học sinh thường viết $\sin 2x = 2\sin x$ và quên dấu trong công thức góc chia đôi; cả hai lỗi đều lộ ra khi thử với một góc.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. viết $\sin 2a$, $\cos 2a$ và $\tan 2a$ theo các hàm số của $a$, và dùng ba dạng của $\cos 2a$;
2. thay $\sin^2 x$ và $\cos^2 x$ bằng các biểu thức theo $\cos 2x$, và tìm sin, côsin và tang của một nửa góc với dấu đúng;
3. dùng công thức nhân ba, và nhờ chúng chứng minh lại rằng $\cos 36^\circ = \frac{1 + \sqrt5}{4}$;
4. viết $\sin x$ và $\cos x$ theo $t = \tan\frac{x}{2}$, và dùng điều này để tìm các bộ ba Pythagore.

## Trước khi bắt đầu

Từ Chương 9, bạn cần công thức cộng @thm:afm-addition, công thức của $\tan(a + b)$ ở @thm:afm-tangent, và dạng một sóng @thm:afm-harmonic. Từ Chương 2, bạn cần các giá trị chính xác của $30^\circ$, $45^\circ$ và $60^\circ$ (@prop:spa-values), và sẽ có ích nếu bạn biết các giá trị của $15^\circ$ và $36^\circ$ tìm được ở đó. Từ Chương 5, bạn cần điểm $(\cos\theta, \sin\theta)$ của góc $\theta$ (@def:uci-sin-cos), các quy tắc đối xứng (@thm:uci-symmetry) và dấu của sin và côsin trong bốn góc phần tư của đường tròn. Từ Chương 6, bạn cần radian. Từ Chương 8, bạn cần $\sin^2\theta + \cos^2\theta = 1$. Từ S12, bạn cần các bộ ba Pythagore (@def:pyth-triple), và từ S16, bạn cần tam giác cân và tam giác đồng dạng.
