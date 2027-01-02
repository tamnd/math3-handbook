---
title: Ghi chú
source: content/A17-matrix-analysis/07-psd-matrices/notes.md
source_hash: "185a3eac"
translator: agent
reviewed_by: ""
---

## Lịch sử

I. Schur chứng minh năm 1911 rằng tích theo từng phần tử của hai ma trận nửa xác định dương là nửa xác định dương [@beltonguillotkhareputinar2019, Theorem 2.12 and its proof]. G. Pólya và G. Szegő nhận xét rằng định lý này và nón đóng cho @prop:psdm-power-series, và họ hỏi về mọi hàm có tính chất này. I. J. Schoenberg trả lời họ năm 1942 bằng @thm:psdm-positive-functions [@beltonguillotkhareputinar2019, Section 3.1]. Belton, Guillot, Khare và Putinar gọi kết quả của ông là một mệnh đề đảo của định lý tích Schur.

Phép kiểm tra của Schoenberg cho các bình phương khoảng cách, @cor:psdm-distances, đến từ bài báo năm 1935 của ông, bài báo này tiếp nối công trình của K. Menger [@beltonguillotkhareputinar2019, Corollary 2.2]. Năm 1938, ông chứng minh rằng một không gian mêtric nhúng được vào không gian Hilbert khi và chỉ khi các hạt nhân $e^{-\lambda^2\rho(x, y)^2}$ là nửa xác định dương. Cùng bài báo đó chỉ ra rằng các lũy thừa $\lVert x - y \rVert^\delta$ với $0 < \delta < 1$ lại là các khoảng cách Hilbert [@beltonguillotkhareputinar2019, Theorem 2.4 and Corollary 2.5]. @thm:psdm-schoenberg và @exr:psdm-distance-powers là các dạng ma trận của những kết quả này.

K. Löwner chứng minh bất đẳng thức của @thm:psdm-loewner-heinz cho các ma trận năm 1934. E. Heinz chứng minh nó năm 1951 cho các toán tử dương trên một không gian Hilbert có số chiều bất kỳ, và G. K. Pedersen đưa ra một chứng minh ngắn hơn năm 1972 [@moslehiannajafi2012, Section 1].

R. V. Kadison chứng minh năm 1952 rằng một ánh xạ dương bảo toàn đơn vị thỏa mãn $\Psi(X^2) \succeq \Psi(X)^2$ với $X$ Hermite. Sau đó M.-D. Choi mở rộng kết quả này cho $X$ chuẩn tắc [@chruscinskikimuramukhamedov2024, Section 2]. Phép chuyển vị là một ánh xạ dương bảo toàn đơn vị mà bất đẳng thức mạnh hơn $\Psi(X^*X) \succeq \Psi(X)^*\Psi(X)$ sai với một số $X$. Choi đặc trưng các ánh xạ dương hoàn toàn bằng ma trận Choi của chúng năm 1975. Các ma trận tương tự xuất hiện sớm hơn trong công trình của J. de Pillis (1967) và A. Jamiołkowski (1972), và dạng $\sum_l V_l^*XV_l$ bắt nguồn từ W. F. Stinespring (1955) và K. Kraus [@watrous2018, Section 2.5].

Trung bình nhân của hai ma trận xác định dương có lẽ xuất hiện lần đầu năm 1975, trong một bài báo của W. Pusz và S. L. Woronowicz. T. Ando đưa ra bản trình bày có hệ thống đầu tiên về các tính chất của nó [@lawsonlim2021, Section 2]. Lawson và Lim liệt kê phương trình Riccati của @exr:psdm-riccati, tính đối xứng, quy tắc tương đẳng, quy tắc nghịch đảo và bất đẳng thức giữa ba trung bình trong số các tính chất cơ bản của nó [@lawsonlim2021, Section 3].

Chúng tôi không mở được 9 bài báo khác và 2 cuốn sách, nên chỉ nêu tên của chúng:

- I. J. Schoenberg, *Positive definite functions on spheres* [@schoenberg1942];
- I. J. Schoenberg, *Metric spaces and positive definite functions* [@schoenberg1938];
- E. Heinz, *Beiträge zur Störungstheorie der Spektralzerlegung* [@heinz1951];
- A. Oppenheim, *Inequalities connected with definite Hermitian forms* [@oppenheim1930];
- R. V. Kadison, *A generalized Schwarz inequality and algebraic invariants for operator algebras* [@kadison1952];
- M.-D. Choi, *Completely positive linear maps on complex matrices* [@choi1975];
- W. Pusz và S. L. Woronowicz, *Functional calculus for sesquilinear forms and the purification map* [@puszworonowicz1975];
- I. Schur, *Bemerkungen zur Theorie der beschränkten Bilinearformen mit unendlich vielen Veränderlichen* [@schur1911];
- K. Löwner, *Über monotone Matrixfunktionen* [@loewner1934];
- R. Bhatia, *Positive Definite Matrices* [@bhatia2007];
- F. Zhang (chủ biên), *The Schur Complement and Its Applications* [@zhang2005].

## Đi tiếp từ đây

Chương 8 nghiên cứu các hàm $f$ với $f(A) \preceq f(B)$ mỗi khi $A \preceq B$. Các lũy thừa $t^r$ với $0 \le r \le 1$ và hàm $t/(1 + t)$ của @ex:psdm-t-over-1-plus-t là các ví dụ đầu tiên, và định lý Löwner mô tả tất cả các hàm này. Phép kiểm tra bằng khối của Mục 7.2 và tích Schur sẽ trở lại ở đó.

Belton, Guillot, Khare và Putinar theo dõi tính dương của ma trận qua hình học khoảng cách và giải tích điều hòa. Họ ghi nhận rằng các kết quả của Schoenberg về các hàm xác định dương được dùng trong học máy [@beltonguillotkhareputinar2019, Remark 2.13]. Lawson và Lim chỉ ra rằng trung bình nhân là trung điểm mêtric duy nhất của $A$ và $B$ đối với một khoảng cách Riemann trên các ma trận xác định dương [@lawsonlim2021, Section 4]. Họ cũng xét các trung bình của nhiều hơn hai ma trận, và các trung bình này dùng để lấy trung bình dữ liệu trong thống kê, ra đa và chẩn đoán hình ảnh y khoa [@lawsonlim2021, Section 2 and Section 5]. Tập C4 dùng nón các ma trận nửa xác định dương cho các bài toán quy hoạch nửa xác định. Trong thông tin lượng tử, các ánh xạ dương hoàn toàn với $\operatorname{tr}\Psi(X) = \operatorname{tr} X$ là các kênh [@watrous2018, Section 2.2], và tập C38 nghiên cứu các trạng thái và các kênh. Tập C1 dùng phần bù Schur cho phép khử, và tập N7 bàn về các toán tử dương trên các không gian Hilbert.

## Sách khác

Watrous trình bày lý thuyết các ánh xạ dương hoàn toàn với các dạng Choi, Kraus và Stinespring và nhiều ví dụ, trong một cuốn sách có miễn phí trên trang web của tác giả [@watrous2018, Section 2.2]. Ông viết ma trận Choi với các thừa số theo thứ tự ngược lại, như đoạn văn sau @def:psdm-choi-matrix giải thích. Bài tổng quan của Belton, Guillot, Khare và Putinar [@beltonguillotkhareputinar2019] là một hướng dẫn dài về các hàm giữ tính dương khi áp dụng cho từng phần tử. Cách đánh số các định lý và các mục của nó mà chúng tôi dùng là của phiên bản 3 trên arXiv. Lawson và Lim [@lawsonlim2021] trình bày trung bình nhân của hai ma trận và của nhiều ma trận. Cuốn sách của Bhatia [@bhatia2007] và cuốn sách về phần bù Schur do F. Zhang chủ biên [@zhang2005] trình bày phần lớn chương này sâu hơn.
