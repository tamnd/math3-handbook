---
title: "Ghi chú"
source: content/N12-spectral-theory/02-self-adjointness/notes.md
source_hash: "d02cc069"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hellinger và Toeplitz chứng minh vào năm 1910 rằng một toán tử đối xứng xác định trên toàn bộ $\ell^2$ thì bị chặn [@hellingertoeplitz1910]. Vậy các toán tử của cơ học lượng tử, vốn đối xứng và không bị chặn, không thể được định nghĩa khắp nơi, và miền xác định trở thành một phần của toán tử.

Cùng năm đó, Weyl nghiên cứu phương trình $-(p u')' + q u = \lambda u$ với một đầu mút kỳ dị [@weyl1910b]. Ông tìm ra các đường tròn lồng nhau của @lem:sadj-weyl-circles, tách trường hợp điểm giới hạn khỏi trường hợp đường tròn giới hạn, và khai triển các hàm tùy ý theo các nghiệm; @exr:sadj-weyl-1910 đi theo lập luận của ông. Công trình của ông có trước lý thuyết trừu tượng hai mươi năm, và nó đã cho thấy rằng một đầu mút kỳ dị chỉ cần một điều kiện biên trong trường hợp đường tròn giới hạn.

Von Neumann xây dựng lý thuyết đó vào năm 1930 [@vonneumann1930], để cho cơ học lượng tử mới một nền tảng vững chắc. Ông định nghĩa toán tử liên hợp của một toán tử không bị chặn và tách các toán tử đối xứng khỏi các toán tử tự liên hợp, mà ông gọi là siêu tối đại. Bằng phép biến đổi Cayley, ông biến việc nghiên cứu các toán tử đối xứng thành việc nghiên cứu các phép đẳng cự. Các chỉ số khuyết và sự mô tả mọi mở rộng đối xứng và tự liên hợp, như trong @thm:sadj-extensions và @exr:sadj-von-neumann-1930, là của ông. Tiêu chuẩn với một phép liên hợp phức, @thm:sadj-von-neumann-conjugation, cũng bắt nguồn từ ông. Stone trình bày đầy đủ lý thuyết này trong cuốn sách năm 1932 của mình [@stone1932].

## Đi tiếp từ đây

Chương 4 chứng minh định lý phổ cho các toán tử tự liên hợp không bị chặn qua phép biến đổi Cayley của @prop:sadj-cayley. Chương 5 chỉ ra rằng các toán tử tự liên hợp đúng là các toán tử sinh của các nhóm unita. Chương 6 chọn một mở rộng của một toán tử đối xứng bị chặn dưới, mở rộng Friedrichs; với $-\frac{d^2}{dx^2}$ trên $C_c^\infty(0, 1)$, nó là điều kiện Dirichlet. Chương 7 mở rộng @exr:sadj-bounded-perturbation thành định lý Kato-Rellich.

## Sách khác

[@reedsimon1972, Section VIII.2] chứng minh tiêu chuẩn cơ bản, và [@reedsimon1975, Section X.1] xét các chỉ số khuyết và các mở rộng von Neumann. [@schmudgen2012, Chapter 3] xét các toán tử đối xứng và tự liên hợp, Chương 13 các mở rộng bằng phép biến đổi Cayley, và Chương 15 các toán tử Sturm-Liouville và định lý luân phiên Weyl, với mọi chi tiết mà chúng ta đã bỏ qua cho hai đầu mút kỳ dị. [@teschl2014, Chapter 2] là một giới thiệu ngắn về tính tự liên hợp và các mở rộng tự liên hợp, và Chương 9 của cuốn đó xét các toán tử Schrödinger một chiều và định lý luân phiên Weyl.

Với thế $\frac{c}{x^2}$ của @prop:sadj-inverse-square, đầu mút $\infty$ ở trường hợp điểm giới hạn theo @prop:sadj-bounded-below. Vậy theo dạng của @cor:sadj-weyl-self-adjoint cho hai đầu mút kỳ dị [@teschl2014, Chapter 9], toán tử cực tiểu trên $C_c^\infty(0, \infty)$ là tự liên hợp cốt yếu đúng khi $c \ge \frac{3}{4}$. Với $c = l(l + 1)$, đây là phần theo bán kính của $-\Delta$ trong $\mathbb{R}^3$ trên các hàm có mômen động lượng $l$, và chỉ $l = 0$ cần một điều kiện, chính là điều kiện đứng sau @exr:sadj-punctured-laplacian.

Mathlib có các toán tử có miền xác định dưới dạng `LinearPMap`, viết là `E →ₗ.[𝕜] F`, và toán tử liên hợp của một toán tử có miền xác định trù mật là `LinearPMap.adjoint`, với miền xác định `LinearPMap.adjointDomain` [@mathlib2026]. Toán tử liên hợp là đóng theo `LinearPMap.adjoint_isClosed`. `IsSelfAdjoint A` có nghĩa là `A` bằng toán tử liên hợp của nó (`LinearPMap.isSelfAdjoint_def`), và `IsSelfAdjoint.dense_domain` và `IsSelfAdjoint.isClosed` nói rằng miền xác định của nó trù mật và nó là đóng. Các toán tử đối xứng xuất hiện qua `LinearPMap.IsFormalAdjoint`. Tiêu chuẩn cơ bản và lý thuyết mở rộng của von Neumann không có trong Mathlib.
