---
title: "Toán tử Toeplitz và định lý giới hạn của Szegő"
source: content/N24-integral-equations/10-toeplitz-szego/index.md
source_hash: "e5a4be3e"
translator: agent
reviewed_by: ""
---

Xét một ma trận cỡ $n$ có các phần tử chỉ phụ thuộc vào hiệu của chỉ số hàng và chỉ số cột. Định thức của ma trận này tăng theo $n$ như thế nào? Những ma trận như vậy xuất hiện khi ta dự báo một tín hiệu ngẫu nhiên từ quá khứ của nó, khi ta giải một phương trình sai phân, và khi ta hỏi hai spin ở xa nhau trong một nam châm phụ thuộc vào nhau ra sao. Ma trận thì lớn, nhưng nó chỉ chứa một dãy số.

::: figure fig:tplz-matrix {fig=n24-tplz-matrix width=0.85}
Bên trái: một ma trận Toeplitz có các phần tử $a_{j-k}$. Các ô cùng màu chứa cùng một số, và chúng nằm trên các đường song song với đường chéo. Các hệ số có chỉ số dương nằm ở dưới đường chéo. Bên phải: một ma trận Hankel có các phần tử $a_{j+k+1}$. Các số bằng nhau của ma trận này nằm trên các đường $j + k = \text{hằng số}$.
:::

Dãy số này gồm các hệ số Fourier của một hàm $a$ trên đường tròn đơn vị, gọi là ký hiệu. Năm 1915, Gábor Szegő chỉ ra rằng trung bình nhân của $a$ cho tốc độ tăng theo hàm mũ của các định thức. Năm 1952, sau một câu hỏi đến từ vật lý, ông tìm ra hằng số đứng trước lũy thừa đó. Câu trả lời dùng các hệ số Fourier của $\log a$.

Chương này chứng minh cả hai định lý. Các ma trận ấy là các góc trên bên trái của một ma trận vô hạn, và ma trận vô hạn này là ma trận của một toán tử trên một không gian các hàm chỉnh hình, không gian Hardy. Vậy phương trình tích phân, định thức của toán tử và hàm phức gặp nhau ở đây. Định lý thứ nhất là một bài toán bình phương tối thiểu với các đa thức. Định lý thứ hai là một định thức của một toán tử theo nghĩa của Chương 2. Ở giữa hai định lý, ta nghiên cứu chính các toán tử: chuẩn, tích, phổ của chúng và các trị riêng của các góc. Mục cuối cho thấy điều gì xảy ra với các ký hiệu có không điểm và có bước nhảy.

## Mục tiêu

Sau chương này bạn có thể:

- tìm ký hiệu của một ma trận Toeplitz, và tính các định thức của ma trận đó bằng một chương trình;
- quyết định một hàm có thuộc không gian Hardy hay không, và dùng việc lôgarit của môđun của một hàm như vậy khả tích;
- tính chuẩn của một toán tử Toeplitz, và đưa ra các cận cho phổ của toán tử đó;
- viết sai số của $T(ab) = T(a) T(b)$ bằng hai toán tử Hankel, và quyết định sai số này có compact hay không;
- tìm tốc độ tăng theo hàm mũ của các định thức từ trung bình nhân của ký hiệu;
- nói được các trị riêng của một ma trận Toeplitz tự liên hợp cỡ lớn phân bố như thế nào;
- tính định thức của $e^{-X} e^Y e^X e^{-Y}$ từ một vết;
- tìm giới hạn của $D_n / G^n$ từ các hệ số Fourier của $\log a$;
- nhận ra một ký hiệu có không điểm hoặc có bước nhảy, và nói được sẽ xuất hiện lũy thừa nào của $n$.

## Kiến thức cần có

Từ Chương 2 bạn cần định thức của toán tử đồng nhất cộng một tích của hai toán tử Hilbert-Schmidt, cùng với vết của tích đó (@sec:fdet-trace-class, @prop:fdet-trace, @thm:fdet-trace-class-determinant). Chương này không dựa vào các Chương 3 đến 9.

Từ N8 bạn cần các hệ số Fourier với đẳng thức Parseval (@thm:ltwo-riesz-fischer, @thm:ltwo-parseval-fejer), định lý Fejér và các nhân tốt (@prop:fejr-fejer-formula, @thm:fejr-fejer, @prop:fejr-poisson-good, @thm:fejr-good-kernel), và các chuỗi Fourier hội tụ tuyệt đối (@thm:fser-absolute-convergence). Từ N5 bạn cần chuỗi lũy thừa và công thức Jensen cho các không điểm của một hàm chỉnh hình (@thm:ent-jensen).

Từ N7 bạn cần toán tử dịch (@def:bop-shift, @prop:bop-shift-isometry), phổ (@def:sptr-spectrum), các toán tử compact (@prop:fred-ideal, @prop:fred-weak-to-norm), bất đẳng thức Hilbert (@thm:bop-hilbert-inequality) và các toán tử Hilbert-Schmidt (@def:cst-hilbert-schmidt). Từ N6 bạn cần các định lý qua giới hạn dưới dấu tích phân (@thm:mct-monotone, @thm:mct-fatou, @thm:mct-dominated), bất đẳng thức Jensen (@prop:lsp-jensen) và các dãy con hội tụ hầu khắp nơi (@prop:lsp-riesz-subsequence). Từ N3 bạn cần chuỗi Neumann (@prop:cmap-neumann) và định lý Weierstrass (@thm:sw-weierstrass). Từ A1 bạn cần công thức cho vết dưới dạng tổng các trị riêng (@thm:trace-det-eigenvalues).

Lời giải của hai bài tập dùng thêm ba định lý: định lý Arzelà-Ascoli từ N3 (@thm:asc-arzela-ascoli), tích vô hạn của hàm sin từ N5 (@thm:ent-sine-product), và định lý Plancherel từ N8 (@thm:plch-plancherel).

Trong chương này đường tròn có độ đo 1, nên một tích phân trên đường tròn là một giá trị trung bình. Tích trong tuyến tính theo biến thứ hai. Hàng và cột của các ma trận được đánh số từ 0. Hai hàm trong $L^1$ được xem là bằng nhau nếu chúng bằng nhau hầu khắp nơi.
