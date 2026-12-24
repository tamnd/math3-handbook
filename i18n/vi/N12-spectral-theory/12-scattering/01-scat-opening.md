---
title: "Một bó sóng va vào một giếng thế"
source: content/N12-spectral-theory/12-scattering/01-scat-opening.md
source_hash: "98416619"
translator: agent
reviewed_by: ""
---

Cho $H = -\frac{d^2}{dx^2} + V$ trên $L^2(\mathbb{R})$ với $V(x) = -\operatorname{sech}^2 x$, và đặt $\psi(t) = e^{-itH} \psi_0$, trong đó $\psi_0$ là một bó sóng Gauss ở xa về bên trái giếng, có số sóng trung bình $k_0 = 0.4$. @fig:scat-opening cho thấy điều xảy ra. Bó sóng đi sang phải với vận tốc $2 k_0$, như một bó sóng tự do, va vào giếng gần thời điểm $t = 60$ và tách ra. Một phần đi tiếp sang phải, phần kia quay lại, và cả hai loang ra như những bó sóng tự do.

Giếng này có trạng thái liên kết $\psi_b = c \operatorname{sech}^\lambda x$ với $\lambda = \frac{\sqrt 5 - 1}{2}$ và năng lượng $-\lambda^2 = -0.382$, như ta thấy khi lấy đạo hàm hai lần. Phần của $\psi(t)$ dọc theo $\psi_b$ là $e^{0.382 i t} \langle \psi_b, \psi_0 \rangle \psi_b$, và nó không bao giờ rời đi; ở đây $|\langle \psi_b, \psi_0 \rangle|^2 = 3 \cdot 10^{-9}$, vì $\psi_0$ xuất phát từ rất xa. Phần còn lại rời khỏi mọi miền bị chặn, như định lý RAGE dự đoán (@thm:ston-rage).

Từ đó nảy ra hai câu hỏi. Thứ nhất, có hay không một trạng thái tự do $\varphi_+$ thỏa mãn
$$ \lVert e^{-itH} \psi_0 - e^{-itH_0} \varphi_+ \rVert \to 0 \qquad (t \to \infty) , $$ {#eq:scat-asymptotic}
và nó phụ thuộc vào $\psi_0$ như thế nào? Câu hỏi này dẫn đến các toán tử sóng (@sec:scat-wave-operators) và đến phương pháp Cook để chứng minh chúng tồn tại (@sec:scat-cook). Thứ hai, có phải mọi trạng thái rời khỏi giếng đều thuộc loại này không? Đó là tính đầy đủ tiệm cận (@sec:scat-completeness). Ánh xạ đi từ quá khứ tự do của một trạng thái đến tương lai tự do của nó là toán tử tán xạ (@sec:scat-scattering-operator).

Trong một chiều, chuyển động tự do ở năng lượng $k^2$ là một cặp sóng phẳng $e^{\pm ikx}$, và thế chỉ trộn chúng với nhau. Hai con số, là hệ số truyền qua $t(k)$ và hệ số phản xạ $r(k)$, cho biết bao nhiêu phần đi qua và bao nhiêu phần quay lại (@sec:scat-one-dimension). Với các hệ số đó, khối lượng truyền qua là $\int |\hat\psi_0|^2 |t|^2$, và công thức này dự đoán giá trị $0.738$ mà bó sóng trong @fig:scat-opening tiến tới (@sec:scat-computing). Các cực điểm của hai hệ số này trong mặt phẳng phức là các trạng thái liên kết và các cộng hưởng (@sec:scat-resonances).

::: check chk:scat-opening
1. Kiểm tra rằng $\operatorname{sech}^\lambda x$ là nghiệm của $-u'' - \operatorname{sech}^2 x \, u = -\lambda^2 u$ khi $\lambda(\lambda + 1) = 1$.
2. Tại $t = 120$, khối lượng bên phải giếng là $0.7365$, trong khi @ex:scat-packet dự đoán $0.7376$. Vì sao hai giá trị này khác nhau?
:::
