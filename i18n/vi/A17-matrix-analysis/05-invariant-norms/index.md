---
title: Các chuẩn bất biến unita
source: content/A17-matrix-analysis/05-invariant-norms/index.md
source_hash: "85ab7e17"
translator: agent
reviewed_by: ""
---

Ma trận $\operatorname{diag}(3, 1)$ cách các ma trận hạng $1$ bao xa? Câu trả lời phụ thuộc vào chuẩn, nhưng trong ba chuẩn thông dụng nó bằng $1$, và $\operatorname{diag}(3, 0)$ là một ma trận gần nhất trong cả ba chuẩn. @fig:uinv-lowrank cho thấy các khoảng cách đến các ma trận $\operatorname{diag}(t, 0)$. Chương này giải thích sự trùng khớp đó. Mỗi chuẩn trong ba chuẩn chỉ nhìn một ma trận qua các giá trị kỳ dị của nó. Vì vậy chuẩn ấy không đổi khi bạn nhân ma trận với các ma trận unita ở bên trái hoặc ở bên phải.

::: figure fig:uinv-lowrank {fig=a17-uinv-lowrank width=0.95}
Khoảng cách từ $\operatorname{diag}(3, 1)$ đến $\operatorname{diag}(t, 0)$ với $0 \le t \le 6$, theo chuẩn toán tử (xanh dương), chuẩn Frobenius (cam) và chuẩn vết (xanh mòng két). Cả ba đường cong có giá trị nhỏ nhất $1$ tại $t = 3$, chấm đen. Đường xanh dương nằm ngang với $2 \le t \le 4$, nên theo chuẩn toán tử ma trận gần nhất không duy nhất.
:::

J. von Neumann đã mô tả mọi chuẩn như vậy vào năm 1937 bằng các hàm trên các danh sách mà ông gọi là các hàm cỡ đối xứng. Với mô tả này, một bất đẳng thức giữa các giá trị kỳ dị cho một bất đẳng thức trong mọi chuẩn bất biến unita cùng một lúc. Ky Fan đưa việc so sánh hai ma trận trong mọi chuẩn như vậy về $n$ chuẩn đặc biệt. Chương kết thúc với các tích của ma trận.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng các chuẩn bất biến unita trên $M_n$ chính là các hàm cỡ đối xứng của các giá trị kỳ dị;
- đi từ một quan hệ trội yếu giữa các giá trị kỳ dị đến một bất đẳng thức trong mọi chuẩn bất biến unita, bằng định lý so sánh chuẩn của Fan;
- chứng minh bất đẳng thức vết von Neumann, tìm chuẩn đối ngẫu của mỗi chuẩn như vậy, và chứng minh bất đẳng thức Hölder cho các chuẩn Schatten;
- chứng minh định lý Mirsky, và tìm một xấp xỉ tốt nhất hạng $k$ và một ma trận unita hoặc Hermite gần nhất trong mọi chuẩn như vậy;
- tính các ma trận phức hợp, và chứng minh các định lý của Weyl và của Horn về tích của các giá trị kỳ dị.

## Kiến thức cần có

Từ A1 bạn cần các [[singular-value|giá trị kỳ dị]] (@def:singular-value), các [[permutation-matrix|ma trận hoán vị]] và [[frobenius-norm|chuẩn Frobenius]]. Từ A2 bạn cần [[polar-decomposition|phân tích cực]] (@thm:spec-polar), phân tích giá trị kỳ dị (@cor:spec-svd), [[schur-form|dạng Schur]] (@thm:spec-schur) và ma trận phức hợp của một [[exterior-power|lũy thừa ngoài]] (@prop:wedge-compound). Từ N1 bạn cần các [[convex-function|hàm lồi]] (@def:convex-function) và phép thử bằng đạo hàm cấp hai (@prop:convex-second-derivative).

Từ Chương 2 bạn cần các giá trị kỳ dị của ma trận khối $J(A)$ (@lem:wmin-jordan-wielandt), các bất đẳng thức Weyl cho giá trị kỳ dị (@thm:wmin-singular) và các trị riêng đơn điệu (@prop:wmin-monotone). Từ Chương 3 bạn cần [[weak-majorization|tính trội yếu]] (@thm:majz-weak), định lý của Hardy, Littlewood và Pólya (@thm:majz-hlp) và [[log-majorization|tính trội theo lôgarit]] (@prop:majz-log). Từ Chương 4 bạn cần [[lidskii-theorem|định lý Lidskii]] (@thm:shor-lidskii) và đường chéo của một ma trận (@prop:shor-singular-diagonal).

Các Mục 5.1 đến 5.5 là phần cốt lõi. Mục 5.7 không dùng các mục trước đó của chương này, nên bạn có thể đọc nó sau Chương 3. Các chứng minh của Chương 6 dùng các Mục 5.2 và 5.4, và Chương 9 dùng Mục 5.7.
