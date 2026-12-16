---
title: Ghi chú
source: content/N3-real-analysis/12-bounded-variation/notes.md
source_hash: "88abdd20"
translator: agent
reviewed_by: ""
---

## Lịch sử

Camille Jordan đưa vào các hàm có biến phân bị chặn trong một ghi chú năm 1881 về chuỗi Fourier [@jordan1881]. Dirichlet đã chứng minh rằng chuỗi Fourier của một hàm đơn điệu từng khúc thì hội tụ. Jordan chỉ ra rằng một hàm có dao động bị chặn theo nghĩa của @def:bv-variation là hiệu của hai hàm tăng, đó là @thm:bv-jordan, và vì vậy chứng minh của Dirichlet mở rộng được cho nó. Cùng khái niệm đó đo độ dài của các đường cong trong mặt phẳng.

Georg Cantor mô tả hàm hằng trên mỗi khoảng một phần ba ở giữa vào năm 1884, trong một bức thư về các tập hoàn hảo được đăng trên Acta Mathematica [@cantor1884]. Ông dùng nó để bác bỏ một đề xuất mở rộng định lý cơ bản của giải tích: một hàm liên tục tăng có thể có đạo hàm bằng $0$ bên ngoài một tập có tổng độ dài $0$ mà không là hàm hằng.

Thomas Joannes Stieltjes đưa ra tích phân của ông trong một công trình dài về liên phân số, đăng vào các năm 1894 và 1895 [@stieltjes1894]. Ông nghiên cứu các liên phân số có các phân số hội tụ dần tới một tích phân của $1/(z + u)$ theo một phân bố khối lượng trên nửa đường thẳng. Ông viết tích phân này dưới dạng giới hạn của các tổng $\sum f(t_i)(\alpha(x_i) - \alpha(x_{i-1}))$, trong đó $\alpha(x)$ là khối lượng trong $[0, x]$. Cùng công trình đó giải bài toán moment: những dãy $c_k$ nào là các moment $\int u^k \, d\alpha$ của một phân bố khối lượng? Stieltjes mất vào cuối năm 1894, trước khi phần thứ hai được đăng.

Năm 1909, trong một ghi chú, Frigyes Riesz chứng minh rằng mọi phiếm hàm tuyến tính liên tục trên $C[a, b]$ là một tích phân Stieltjes theo một hàm có biến phân bị chặn, đó là @thm:bv-riesz [@riesz1909]. Jeremy Gray lần theo các công trình dẫn tới định lý này và các dạng sau này của nó cho độ đo [@gray1984]. Năm 1936, Laurence Chisholm Young chỉ ra rằng tích phân tồn tại với một số cặp hàm không có biến phân bị chặn, dưới một điều kiện về dao động của chúng thuộc loại trong @exr:bv-young [@young1936].

## Đi tiếp từ đây

N6 biến một hàm tăng $\alpha$ thành một độ đo, độ đo Lebesgue-Stieltjes, gán cho khoảng $(x, y]$ khối lượng $\alpha(y) - \alpha(x)$. Ở đó tích phân theo $\alpha$ áp dụng cho mọi hàm đo được, và định lý Lebesgue chỉ ra rằng một hàm có biến phân bị chặn có đạo hàm tại hầu hết mọi điểm. Hàm Cantor là ví dụ chuẩn về một hàm có đạo hàm bằng $0$ hầu khắp nơi. N7 phát biểu định lý biểu diễn Riesz cho các không gian compact bằng ngôn ngữ độ đo, và đồng nhất không gian đối ngẫu của $C(K)$. Trong xác suất, P1 mô tả mỗi biến ngẫu nhiên bằng hàm phân phối của nó, và giá trị trung bình của @eq:bv-mean là kỳ vọng của nó. Các tập về giải tích Fourier chứng minh định lý của Dirichlet và Jordan về sự hội tụ của chuỗi Fourier của các hàm có biến phân bị chặn. Tích phân Young là điểm khởi đầu của lý thuyết đường thô cho các quá trình ngẫu nhiên.

## Sách khác

[@rudin1976, Chapter 6] định nghĩa tích phân Riemann-Stieltjes bằng tổng trên, tổng dưới và phép làm mịn, cho các hàm tích phân theo tăng, và chứng minh sự tồn tại với các hàm dưới dấu tích phân liên tục, phép đổi biến và mối liên hệ với các hàm tích phân theo dạng bậc thang và dạng trơn. Sách xét biến phân bị chặn cho các đường cong. [@apostol1974, Chapter 7] làm việc với phép làm mịn, và chứng minh tích phân từng phần, công thức lấy tổng Euler, định lý giá trị trung bình thứ hai và vai trò của các điểm gián đoạn chung, gần với chương này. Chương 6 của sách đó xét các hàm có biến phân bị chặn và các đường cong khả trường. Trong Mathlib, biến phân của một hàm trên một tập là `eVariationOn`, một hàm có biến phân bị chặn thỏa mãn `BoundedVariationOn`, và hàm biến phân là `variationOnFromTo`. Tính cộng tính @prop:bv-additive là `eVariationOn.Icc_add_Icc`. @thm:bv-jordan là `LocallyBoundedVariationOn.exists_monotoneOn_sub_monotoneOn`. Các hàm đơn điệu và các hàm Lipschitz có biến phân bị chặn theo `MonotoneOn.locallyBoundedVariationOn` và `LipschitzOnWith.locallyBoundedVariationOn`, và `LocallyBoundedVariationOn.ae_differentiableWithinAt` là định lý Lebesgue ở trên. Tập Cantor là `cantorSet`. Mathlib không có tích phân Riemann-Stieltjes: nó dùng `StieltjesFunction`, một hàm tăng liên tục bên phải, và độ đo của nó, với `StieltjesFunction.measure_Ioc` cho khối lượng của $(x, y]$ [@mathlib2026].
