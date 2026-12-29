---
title: "Hai tên gọi, hai đẳng thức"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/01-uafe-opening.md
source_hash: "2b68d149"
translator: agent
reviewed_by: ""
---

Chương 1 bắt đầu bằng một câu hỏi. Kiểu $\mathbf{2}$ có hai cách ghép với chính nó: ánh xạ đồng nhất và phép đổi chỗ $\mathrm{exch}$, đưa $0_{\mathbf{2}}$ tới $1_{\mathbf{2}}$ và đưa $1_{\mathbf{2}}$ tới $0_{\mathbf{2}}$. Kiểu $\mathbf{2} = \mathbf{2}$ của vũ trụ $\mathcal{U}_0$ có bao nhiêu phần tử? Các quy tắc của Chương 1 cho một phần tử, $\mathrm{refl}_{\mathbf{2}}$, và không cho phần tử thứ hai nào. Chương này thêm tiên đề đơn trị. Tiên đề biến phép đổi chỗ thành một đường thứ hai từ $\mathbf{2}$ tới $\mathbf{2}$, và @sec:uafe-univalence chứng minh rằng đường này khác $\mathrm{refl}_{\mathbf{2}}$.

Một đường giữa hai kiểu mang mọi thứ đi theo nó. Hãy xem phép toán “và” trên $\mathbf{2}$, với $1_{\mathbf{2}}$ là “đúng”. Bảng của nó có một ô $1_{\mathbf{2}}$, tại cặp $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. Bây giờ hãy đổi tên mỗi phần tử theo phép đổi chỗ, ở cả hai đối số và ở giá trị. Bảng mới có một ô $0_{\mathbf{2}}$, tại cặp $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, và đó là bảng của phép “hoặc”. Đơn vị $1_{\mathbf{2}}$ của phép “và” trở thành đơn vị $0_{\mathbf{2}}$ của phép “hoặc”. @fig:uafe-and-or vẽ hai bảng này.

::: figure fig:uafe-and-or {fig=f11-uafe-and-or width=0.8}
Bảng của phép “và” ở bên trái và bảng của phép “hoặc” ở bên phải. Mỗi mũi tên đổi tên một ô theo phép đổi chỗ: các đối số $(b, b')$ trở thành $(\mathrm{exch}(b), \mathrm{exch}(b'))$, và giá trị $v$ trở thành $\mathrm{exch}(v)$. Vậy vị nhóm $(\mathbf{2}, \mathrm{and}, 1_{\mathbf{2}})$ đi tới vị nhóm $(\mathbf{2}, \mathrm{or}, 0_{\mathbf{2}})$.
:::

Trong lý thuyết tập hợp, ta nói rằng hai vị nhóm này đẳng cấu, và với mỗi tính chất ta chứng minh rằng các vị nhóm đẳng cấu cùng có tính chất đó. Trong chương này, phép đổi chỗ cho một đường $\mathrm{ua}(\mathrm{exch})$ từ $\mathbf{2}$ tới chính nó. Phép vận chuyển dọc theo đường này, trong họ của các cấu trúc ấy, đưa phép “và” tới phép “hoặc”, và @sec:uafe-structure thực hiện phép tính này. Khi đó mỗi phát biểu về vị nhóm thứ nhất cũng đúng cho vị nhóm thứ hai, mà không cần một chứng minh riêng.

Tiên đề có một tác dụng thứ hai, đối với các hàm. Hai hàm $f, g : A \to B$ mà $f(x) = g(x)$ với mỗi $x$ không nhất thiết bằng nhau theo các quy tắc của Chương 1. @sec:uafe-funext suy ra từ tính đơn trị rằng chúng bằng nhau. Đó là tính ngoại diên của hàm, mà F7 đã phát biểu nhưng không chứng minh (@thm:idty-ua-funext). Nhờ nó, @sec:uafe-property chứng minh rằng “$f$ là một tương đương” không mang dữ liệu nào ngoài $f$. Sau đó @sec:uafe-universal và @sec:uafe-families chứng minh các tính chất phổ dụng của các phép tạo kiểu và của vũ trụ.

Thứ tự của chương như sau. @sec:uafe-univalence phát biểu tiên đề và những hệ quả đầu tiên của nó. @sec:uafe-induction suy ra một nguyên lý quy nạp cho các tương đương. @sec:uafe-funext chứng minh tính ngoại diên của hàm, và các mục từ @sec:uafe-property đến @sec:uafe-structure dùng nó. @sec:uafe-known cho biết những gì đã biết về tiên đề này và về các mô hình của nó.

::: check chk:uafe-opening

1. Hãy viết bảng của phép “và” thành bốn giá trị tại $(0_{\mathbf{2}}, 0_{\mathbf{2}})$, $(0_{\mathbf{2}}, 1_{\mathbf{2}})$, $(1_{\mathbf{2}}, 0_{\mathbf{2}})$ và $(1_{\mathbf{2}}, 1_{\mathbf{2}})$. Đổi tên theo phép đổi chỗ và kiểm tra rằng bạn thu được phép “hoặc”.
2. Hãy đổi tên bảng của phép “hoặc” theo cách ghép đồng nhất. Bạn thu được bảng nào?
3. Hàm $x \mapsto 0_{\mathbf{2}}$ là một hàm hằng. Hãy đổi tên nó theo phép đổi chỗ, ở đối số và ở giá trị. Bạn thu được hàm nào?
:::
