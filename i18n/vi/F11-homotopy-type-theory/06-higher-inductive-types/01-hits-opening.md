---
title: "Dán hai chiếc que"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/01-hits-opening.md
source_hash: "d4154d90"
translator: agent
reviewed_by: ""
---

Lấy hai chiếc que và dán các đầu của chúng: đầu bên trái của que thứ nhất với đầu bên trái của que thứ hai, và đầu bên phải với đầu bên phải. Bạn được một chiếc nhẫn. Lấy hai chiếc nắp tròn và một ống ngắn, rồi dán vành của mỗi nắp vào một đầu của ống. Bạn được một quả bóng, hay chính xác hơn là bề mặt của nó. Trong cả hai trường hợp, ta bắt đầu với các mảnh đơn giản và nói những điểm nào được dán vào nhau. Kết quả có một cái lỗ, hay một khoảng rỗng bên trong, mà không mảnh nào tự nó có.

Tô pô làm cho điều này chính xác nhờ các không gian thương: một điểm của không gian đã dán là một lớp các điểm của các mảnh. Lúc bắt đầu, lý thuyết kiểu không có phép lấy thương nào thuộc loại này. Nó có các đường. Dán một điểm $x$ với một điểm $y$ là thêm một đường $x = y$. Vì vậy một kiểu được dán từ các mảnh được cho bởi các điểm của nó và bởi một số đường của nó. Một kiểu như thế là một *kiểu quy nạp bậc cao*. Các quy tắc của nó liệt kê các hàm tạo điểm, như với $\mathbb{N}$, và các hàm tạo đường, vốn không có gì tương ứng ở $\mathbb{N}$.

Hãy làm điều đó cho chiếc nhẫn. Hai đầu của một chiếc que là hai điểm, và bản thân chiếc que là một đường giữa chúng. Hai chiếc que cho hai điểm $x$, $y$ và hai đường $p, q : x = y$. Đường nối $p \bullet q^{-1}$ là một vòng tại $x$. Ta cũng có thể làm chiếc nhẫn từ một điểm và một vòng, nếu ta co một chiếc que về một điểm. Hình số tám là một điểm với hai vòng. Với mặt cầu của @fig:hits-sphere-tower, hãy lấy hai điểm $\mathrm{N}$ và $\mathrm{S}$, và thêm một đường từ $\mathrm{N}$ tới $\mathrm{S}$ cho mỗi điểm của đường tròn. Các đường này là các kinh tuyến, và đường tròn gồm các điểm giữa của chúng là xích đạo.

Chương này đưa ra mỗi phép dựng đó dưới dạng một kiểu, với các quy tắc theo phong cách của Chương 1. Đường tròn có một điểm và một vòng. Một đối tích thớ dán hai kiểu dọc theo một kiểu thứ ba. Phép treo, mặt cầu $S^n$, phép nối hai kiểu và tổng nêm là các đối tích thớ. Nhưng một danh sách các điểm và các đường đặt ra một câu hỏi.

Giả sử một kiểu $X$ được cho bởi các điểm và các đường của nó. Một hàm đi ra từ $X$ là gì? Với $\mathbb{N}$, câu trả lời là hàm khử: hãy cho một giá trị tại $0$ và một bước đi từ giá trị tại $n$ tới giá trị tại $n + 1$. Với $X$, ta cần một giá trị tại mỗi hàm tạo điểm và một đường tại mỗi hàm tạo đường. Khi đó ta phải hỏi hàm khử làm gì trên một hàm tạo đường. Đó là một phán đoán, như trên các điểm, hay chỉ là một đường? Và khi nào thì hai hàm như thế trùng nhau? Câu trả lời cho câu hỏi cuối là tính chất phổ dụng của mỗi kiểu. Tính chất đó nói rằng việc cho một hàm đi ra từ kiểu ấy tương đương với việc cho dữ liệu của hàm trên các hàm tạo. Ta chứng minh một tính chất như thế cho mỗi kiểu của chương. Sau đó ta chứng minh rằng một kiểu được xác định bởi các hàm đi ra từ nó, và ta dùng điều này để so sánh các kiểu với nhau.

::: check chk:hits-opening

1. Một chiếc nhẫn được dán từ hai chiếc que. Hãy viết nó thành một kiểu với hai điểm và hai đường. Vòng nào tại điểm thứ nhất đi quanh chiếc nhẫn đúng một lần?
2. Hình số tám là một điểm với hai vòng $a$ và $b$. Hãy nêu hai vòng tại điểm đó chỉ khác nhau ở thứ tự của $a$ và $b$.
3. Để định nghĩa một hàm $f$ đi ra từ chiếc nhẫn có một điểm $\mathrm{base}$ và một vòng $\mathrm{loop}$ vào một kiểu $A$, bạn phải cho dữ liệu nào? Đường $\mathrm{ap}_f(\mathrm{loop})$ phải là gì?
:::
