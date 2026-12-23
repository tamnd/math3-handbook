---
title: "Nguyên tử hiđrô có tự liên hợp không?"
source: content/N12-spectral-theory/07-perturbation-theory/01-krel-opening.md
source_hash: "91d9ba12"
translator: agent
reviewed_by: ""
---

Năm 1926, Schrödinger tìm ra các mức năng lượng của hiđrô như các trị riêng của một toán tử vi phân. Trong hệ đơn vị mà $\hbar^2/2m$ và bình phương của điện tích đều bằng $1$, toán tử này là
$$ H u = -\Delta u - \frac{1}{|x|} u , \qquad u \in C_c^\infty(\mathbb{R}^3) . $$ {#eq:krel-hydrogen}
Nó được định nghĩa tốt, vì $\int_{|x| < 1} |x|^{-2} \, dx = 4\pi$ theo tọa độ cực (@thm:cvar-polar), nên $u/|x| \in L^2(\mathbb{R}^3)$. Nó đối xứng, vì thế $V(x) = -1/|x|$ là thực. Với $\psi(x) = e^{-|x|/2}$ và $r = |x| > 0$, $\Delta \psi = (\frac14 - \frac1r) \psi$, nên $H \psi = -\frac14 \psi$ ở ngoài gốc tọa độ. Đây là trạng thái cơ bản của hiđrô, với năng lượng $-\frac14$ (@fig:krel-opening).

Sự tiến hóa theo thời gian $e^{-itH}$ và các độ đo phổ chỉ tồn tại với một toán tử tự liên hợp (@thm:spub-spectral). Nhiều mở rộng tự liên hợp sẽ cho nhiều định luật vật lý, với các phổ khác nhau. Vậy câu hỏi là $H$ có đúng một mở rộng tự liên hợp hay không, tức là bao đóng của nó có tự liên hợp hay không.

Với một thế thực bị chặn, câu trả lời là có: $-\Delta + V$ tự liên hợp trên $H^2(\mathbb{R}^3)$ theo phần 3 của @prop:sadj-sum-product, và thu hẹp của nó lên $C_c^\infty(\mathbb{R}^3)$ là tự liên hợp cốt yếu. Nhưng $1/|x|$ không bị chặn. Phương pháp của Weyl trong Chương 2 xét từng mômen động lượng một và không dùng được khi có nhiều electron. Kato trả lời câu hỏi này cho mọi nguyên tử vào năm 1951 [@kato1951]. Ý tưởng của ông là phần kỳ dị của $V$ nhỏ so với $-\Delta$. Với hàm Gauss $u = e^{-r^2/2s^2}$ được chuẩn hóa trong $L^2$, $\lVert \nabla u \rVert^2 = \frac{3}{2s^2}$, còn $\langle u, V u \rangle = -\frac{2}{\sqrt\pi \, s}$. @sec:krel-relative biến điều này thành một định nghĩa, và @sec:krel-kato-rellich chứng minh định lý Kato.

::: check chk:krel-opening
1. Chứng minh rằng $\psi(x) = e^{-|x|/2}$ thuộc $H^2(\mathbb{R}^3)$ nếu thừa nhận rằng $\Delta \psi$ theo nghĩa yếu là hàm $(\frac14 - \frac1r) \psi$. $\psi / |x|$ có thuộc $L^2$ không?
2. Với hàm Gauss đã chuẩn hóa, tìm độ rộng $s$ mà tại đó $|\langle u, V u \rangle| = \lVert \nabla u \rVert^2$, và chứng minh rằng $|\langle u, V u \rangle| / \lVert \nabla u \rVert^2 \to 0$ khi $s \to 0$.
:::
