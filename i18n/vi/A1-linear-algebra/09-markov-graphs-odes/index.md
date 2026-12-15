---
title: Xích Markov, đồ thị và phương trình vi phân
source: content/A1-linear-algebra/09-markov-graphs-odes/index.md
source_hash: "1ee2474e"
translator: agent
reviewed_by: ""
---

Nhiều quá trình thay đổi theo từng bước, hay từ thời điểm này sang thời điểm khác, theo một quy tắc tuyến tính. Tỉ lệ dân số ở thành phố và ở ngoại ô năm sau là một tổ hợp cố định của các tỉ lệ năm nay. Thứ hạng của một trang web là tổng có trọng số của thứ hạng các trang liên kết tới nó. Gần một điểm cân bằng, tốc độ thay đổi của hai đại lượng trong một phản ứng hóa học hay trong một mô hình thú săn mồi và con mồi là các tổ hợp của chính hai đại lượng đó. Trong mỗi trường hợp, một ma trận $A$ dịch chuyển một trạng thái $\mathbf{x}$, và ta hỏi về lâu dài trạng thái đó đi tới đâu.

::: figure fig:dynamics-opening {fig=a1-dynamics-opening width=0.75}
Dòng của $\mathbf{x}' = A\mathbf{x}$ với $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$. Mỗi đường cong là một nghiệm, và các mũi tên chỉ hướng chuyển động của nó. Hai đường thẳng riêng (tô màu nhấn) mang các nghiệm thẳng: trên đường thẳng qua $(1, 2)$, chúng đi ra xa như $e^{3t}$, còn trên đường thẳng qua $(1, -2)$, chúng đi vào như $e^{-t}$. Mọi nghiệm khác đi vào dọc theo đường thẳng thứ hai và đi ra dọc theo đường thẳng thứ nhất.
:::

@fig:dynamics-opening cho câu trả lời với một hệ phương trình vi phân. Các nghiệm là những đường cong, nhưng có hai đường thẳng mang các nghiệm thẳng: các đường thẳng riêng của $A$. Dọc theo một đường, nghiệm tăng như $e^{3t}$, còn dọc theo đường kia, nó giảm như $e^{-t}$, trong đó 3 và $-1$ là các trị riêng. Mọi nghiệm là tổ hợp của hai nghiệm này, nên về lâu dài mỗi nghiệm đi theo đường thẳng riêng của trị riêng lớn hơn. Đây là ý tưởng của cả chương: các trị riêng và vectơ riêng của Chương 8 quyết định dáng điệu về lâu dài.

Chương này xét ba loại hệ. Một xích Markov dịch chuyển các xác suất bằng một ma trận có tổng mỗi cột bằng 1. Một ma trận như vậy luôn có trị riêng 1, và vectơ riêng ứng với nó là trạng thái dừng mà xích tiến tới; việc xếp hạng các trang web bằng PageRank là một ví dụ. Một đồ thị có một ma trận Laplace; không gian null của ma trận này đếm số mảnh của đồ thị, còn trị riêng thứ hai của nó đo mức độ gắn kết của đồ thị. Một hệ phương trình vi phân $\mathbf{x}' = A\mathbf{x}$ có nghiệm $e^{tA}\mathbf{x}_0$, với hàm mũ của một ma trận, và phần thực của các trị riêng của $A$ quyết định các nghiệm tăng lên hay tắt dần.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một xích Markov dưới dạng $\mathbf{x}_{k+1} = P\mathbf{x}_k$, tìm trạng thái dừng của nó, và nói khi nào xích hội tụ tới trạng thái đó;
- lập ma trận PageRank của một mạng web nhỏ và tính các thứ hạng bằng phương pháp lũy thừa;
- viết ma trận liên thuộc và ma trận Laplace của một đồ thị, và đọc ra số mảnh liên thông từ không gian null của ma trận Laplace;
- giải $\mathbf{x}' = A\mathbf{x}$ bằng các vectơ riêng của $A$, và phác họa chân dung pha của một hệ $2 \times 2$;
- tính $e^{tA}$ cho một ma trận chéo hóa được, và cho một vài ma trận không chéo hóa được;
- dựa vào các trị riêng để xác định một phương trình vi phân hay một phép lặp có ổn định hay không.

## Kiến thức cần có

Bạn cần các [[eigenvalue|trị riêng]], [[eigenvector|vectơ riêng]] và các ma trận [[diagonalizable]] của Chương 8, cùng công thức $A^k = PD^kP^{-1}$ của @sec:recurrences, phương pháp lũy thừa của @sec:power-method và dạng thực của @sec:complex-eigenvalues. Từ Chương 3, bạn cần [[adjacency-matrix|ma trận kề]] của một đồ thị và các đường đi của @sec:walks. @sec:laplacian dùng [[null-space|không gian null]] của Chương 4 và, cho một nhận xét, định lý phổ của Chương 12. @sec:linear-odes và @sec:matrix-exponential dùng một chút giải tích: đạo hàm của $e^{at}$, của $\cos t$ và của $\sin t$, quy tắc đạo hàm của tích, và sự kiện rằng một hàm số có đạo hàm bằng không trên một khoảng thì là hằng số. Mỗi mục đều nói rõ nó dùng những sự kiện nào trong số này.
