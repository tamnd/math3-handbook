---
title: Tích phân đường và trường vectơ
source: content/N2-multivariable-calculus/12-line-integrals/index.md
source_hash: "15a85257"
translator: agent
reviewed_by: ""
---

Một chiếc thuyền vượt sông theo một lộ trình cong, và dòng nước đẩy nó. Ở chỗ thuyền đi xuôi theo dòng nước, dòng nước giúp nó; ở chỗ thuyền đi ngang hoặc ngược dòng, dòng nước không giúp hoặc còn hãm thuyền lại. Để tìm tổng sự giúp sức của dòng nước, hãy cắt lộ trình thành những đoạn ngắn. Trên mỗi đoạn, nhân độ dài của đoạn với thành phần của dòng nước dọc theo đoạn đó, rồi cộng lại. Ở giới hạn, tổng này là một tích phân đường: tích phân của một trường vectơ dọc theo một đường cong. Trong @fig:li-work-along-curve trường đẩy sang phải và lên trên, và đường cong là một sóng sin. Trên các phần nét liền, trường giúp chuyển động, còn trên phần nét đứt nó hãm chuyển động.

::: figure fig:li-work-along-curve {fig=n2-work-along-curve width=1}
Trường $\mathbf{F}(x, y) = (y + 0.4, \, 0.6)$ (các mũi tên xám) và đường cong $\boldsymbol{\gamma}(t) = (t, \sin t)$ với $0 \le t \le 2\pi$. Tại năm điểm, vận tốc $\boldsymbol{\gamma}'(t)$ (màu đen) và trường $\mathbf{F}(\boldsymbol{\gamma}(t))$ (có màu) xuất phát từ điểm của đường cong. Ở chỗ góc giữa chúng nhỏ hơn một góc vuông, $\mathbf{F} \cdot \boldsymbol{\gamma}' > 0$ và đường cong được vẽ nét liền. Trên phần nét đứt, $\mathbf{F} \cdot \boldsymbol{\gamma}' < 0$. Tích phân đường $\int_0^{2\pi} \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ bằng $0.8\pi$.
:::

Trong vật lý, một trường lực sinh công lên một hạt chuyển động dọc theo một đường cong, và công là tích phân đường của lực. Cùng tích phân đó cho lưu lượng của một chất lỏng dọc theo một đường cong đóng, và độ thay đổi của một thế giữa hai điểm. Trong chương này ta định nghĩa các trường vectơ và tích phân đường của chúng, và chứng tỏ rằng tích phân đường không phụ thuộc vào cách tham số hóa đường cong. Sau đó ta gặp sự kiện hữu ích nhất của chương, định lý gradient: nếu trường là gradient của một hàm $f$, thì tích phân đường bằng $f(\text{điểm cuối}) - f(\text{điểm đầu})$, với mọi đường cong giữa hai điểm đó. Các trường loại này là bảo toàn. Ta tìm một phép thử cho chúng, $\partial P / \partial y = \partial Q / \partial x$, và chứng minh rằng phép thử này là đủ trên các tập lồi và các tập hình sao. Cuối cùng, trường góc $(-y, x) / (x^2 + y^2)$ thỏa mãn phép thử trên mặt phẳng bỏ đi gốc tọa độ, nhưng nó không phải là một gradient ở đó. Tích phân đường của nó đếm số lần một đường cong đóng đi vòng quanh gốc tọa độ. Số vòng quấn này cho một chứng minh của định lý cơ bản của đại số trong phần bài tập.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ một trường vectơ của mặt phẳng và tìm các đường dòng của nó trong những trường hợp đơn giản;
- tính tích phân đường của các hàm theo độ dài cung, và tích phân đường của các trường vectơ, dọc theo các đường cong trơn từng khúc;
- giải thích vì sao một tích phân đường không thay đổi qua một phép tham số hóa lại, và vì sao nó đổi dấu khi hướng thay đổi;
- phát biểu và chứng minh định lý gradient, và dùng nó để tính công mà không cần tham số hóa;
- quyết định một trường có bảo toàn hay không, tìm một hàm thế, và chứng minh phép thử $\partial P / \partial y = \partial Q / \partial x$ trên các tập hình sao;
- tính số vòng quấn của một đường cong đóng quanh một điểm, và giải thích vì sao trường góc là trường đóng nhưng không phải là một gradient.

## Kiến thức cần có

Từ Chương 3 bạn cần các đường cong tham số hóa, vận tốc của chúng, tham số hóa lại và độ dài cung (@def:parametrized-curve, @def:cur-velocity, @def:reparametrization, @thm:arc-length-integral). Từ Chương 4 bạn cần đạo hàm riêng, gradient và lớp $C^1$ (@def:partial-derivative, @def:gradient, @def:class-c1-rn), từ Chương 5 quy tắc dây chuyền (@thm:chain-rule-rn), và từ Chương 6 định lý Schwarz về các đạo hàm riêng hỗn hợp (@thm:schwarz). Từ Chương 2 bạn cần các tập mở, tập liên thông đường và tập lồi (@def:open-set, @def:path-connected), và định lý Heine và Cantor về tính liên tục đều (@thm:uniform-continuity-rn). Từ N1 bạn cần hai dạng của định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second) và quy tắc đổi biến (@thm:substitution).
