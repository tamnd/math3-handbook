---
title: Ghi chú
source: content/N5-complex-analysis/13-elliptic/notes.md
source_hash: "9b28b3a7"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các tích phân eliptic đến từ hình học và cơ học. Độ dài của một elip, cung của đường lemniscate và chu kỳ của một con lắc dẫn tới các tích phân của $1/\sqrt{p(t)}$ với $p$ bậc ba hoặc bậc bốn. Euler và Legendre tìm ra nhiều hệ thức giữa chúng. Gauss tính trung bình cộng-nhân của $1$ và $\sqrt2$ và nhận thấy ngày 30 tháng 5 năm 1799 rằng nó bằng $\pi/\varpi$. Ông ghi trong nhật ký rằng điều này sẽ mở ra một lĩnh vực mới của giải tích, nhưng ông công bố rất ít về nó. David Cox kể lại câu chuyện này và theo dõi trung bình đó vào lý thuyết các hàm modula [@cox1984].

Niels Henrik Abel đảo ngược tích phân năm 1827 [@abel1827b]. Ông nghiên cứu hàm ngược của tích phân, mở rộng nó cho các đối số phức, và thấy rằng nó có hai chu kỳ độc lập. Ông cũng chia đường lemniscate thành các cung bằng nhau bằng thước và compa, như trong @exr:ell-lemniscate. Carl Gustav Jacob Jacobi công bố lý thuyết riêng của ông về các hàm ngược năm 1829 [@jacobi1829], với các phép biến đổi của chúng và các khai triển của chúng thành chuỗi theta.

Năm 1847, Joseph Liouville giảng một khóa bài giảng riêng trong đó hàm tuần hoàn kép là điểm xuất phát. Ông chứng minh rằng một hàm như vậy không có cực điểm thì là hằng, và suy ra từ đó các kết quả của @sec:ell-liouville. Carl Wilhelm Borchardt công bố các ghi chép của ông về các bài giảng này năm 1880 [@borchardt1880], và định lý về các hàm nguyên bị chặn vẫn mang tên Liouville. Cũng trong năm 1847, Gotthold Eisenstein dựng các hàm eliptic từ các tổng trên một dàn, và nghiên cứu các chuỗi kép mà ngày nay mang tên ông [@eisenstein1847].

Karl Weierstrass lấy hàm $\wp$, phương trình vi phân của nó và các bất biến $g_2$ và $g_3$ làm nền tảng cho các bài giảng của ông, từ những năm 1860 trở đi. Ông không tự công bố chúng. Hermann Amandus Schwarz tập hợp các công thức của những bài giảng này [@schwarz1893]. Cuốn sách của Henry McKean và Victor Moll trình bày toàn bộ chủ đề từ phía giải tích phức, từ xuyến tới nhóm modula và đường lemniscate [@mckeanmoll1997].

## Đi tiếp từ đây

Các đường cong eliptic trên các số hữu tỉ là một chủ đề trung tâm của lý thuyết số. Các điểm của chúng tạo thành một nhóm hữu hạn sinh, và luật nhóm của @sec:ell-curves là điểm khởi đầu của lý thuyết đó. Nhóm modula và hàm $j$ của @sec:ell-modular là ví dụ đầu tiên của các hàm modula và dạng modula. Các chuỗi $G_k(\tau)$ là các dạng modula trọng số $k$, và $j$ có khai triển $j(\tau) = q^{-1} + 744 + 196884 q + \cdots$ theo $q = e^{2\pi i \tau}$. Xuyến là một mặt Riemann compact có giống $1$, và định lý đơn trị hóa xử lý mọi mặt Riemann theo cách tương tự.

## Sách khác

[@ahlfors1979, Chapter 7] trình bày các hàm eliptic với $\wp$, phương trình vi phân và hàm modula $\lambda$. [@steinshakarchi2003, Chapter 9] trình bày hàm $\wp$ và các chuỗi Eisenstein, cùng với các khai triển của chúng theo $q$. [@serre1973, Chapter VII] trình bày nhóm modula, miền cơ bản của nó và các dạng modula, và chứng minh rằng $j$ là toàn ánh. [@mckeanmoll1997] trình bày toàn bộ chương này, và cả trung bình cộng-nhân.

Trong Mathlib [@mathlib2026], một dàn được cho bởi một `PeriodPair`, với `PeriodPair.lattice`. Hàm $\wp$ là `PeriodPair.weierstrassP`, với `PeriodPair.periodic_weierstrassP` và `PeriodPair.weierstrassP_neg`, và đạo hàm của nó là `PeriodPair.derivWeierstrassP`. Các bất biến là `PeriodPair.g₂` và `PeriodPair.g₃`, và `PeriodPair.derivWeierstrassP_sq` là @thm:ell-differential-equation. Miền cơ bản là `ModularGroup.fd`, và `ModularGroup.exists_smul_mem_fd` là khẳng định thứ nhất của @prop:ell-fundamental-domain. Các đường cong bậc ba là `WeierstrassCurve`, với điều kiện `WeierstrassCurve.IsElliptic`, bất biến `WeierstrassCurve.j` và nhóm các điểm `WeierstrassCurve.Affine.Point`. Các định lý Liouville và Abel cho hàm eliptic, @thm:ell-rational-in-wp, @thm:ell-addition và @thm:ell-uniformization chưa có trong Mathlib.

## Liên kết

A3 trình bày các dàn như các nhóm và các nhóm thương như $\mathbb{C}/\Lambda$. T4 trình bày các đường cong eliptic trên các số hữu tỉ, nơi luật nhóm của @sec:ell-curves là điểm khởi đầu. T7 trình bày các dạng modula, chủ đề mà các hàm $G_k(\tau)$ và $j$ mở ra. G6 trình bày xuyến như một mặt Riemann có giống $1$.
