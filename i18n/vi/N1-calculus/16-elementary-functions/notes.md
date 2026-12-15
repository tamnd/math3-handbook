---
title: Ghi chú
source: content/N1-calculus/16-elementary-functions/notes.md
source_hash: "812630dd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chuỗi của sin, côsin và arctang được tìm ra đầu tiên ở Kerala, miền nam Ấn Độ, bởi Madhava, người sống từ khoảng năm 1350 đến khoảng năm 1425. Với $x = 1$ trong chuỗi của arctang, ông có chuỗi của @prop:leibniz-pi cho $\pi/4$, hơn hai trăm năm trước khi Gregory và Leibniz tìm lại nó ở châu Âu [@oconnor2000m]. Archimedes đã tính các đa giác của @sec:elem-irrational đến 96 cạnh, bằng tay và với các cận cẩn thận cho từng căn bậc hai, và phát biểu $3\tfrac{10}{71} < \pi < 3\tfrac17$ trong tác phẩm *Đo đường tròn* của ông [@heath1921].

Leonhard Euler đặt các hàm này vào trung tâm của giải tích. Cuốn *Dẫn nhập vào giải tích các đại lượng vô cùng* năm 1748 của ông xem hàm mũ, lôgarit, sin và côsin là các hàm cho bởi chuỗi, không còn là các độ dài trong một hình vẽ. Euler cũng cố định các chữ cái $e$ và $\pi$ [@oconnor1998e]. Cũng cuốn sách đó đưa ra công thức $e^{ix} = \cos x + i \sin x$, nối các chuỗi của $\exp$, $\sin$ và $\cos$ với nhau qua số phức. Tập sách này chỉ dùng số thực, nên công thức đó không xuất hiện ở đây. Nó giải thích vì sao chuỗi của $\sin$ và $\cos$ trông giống các phần của chuỗi của $\exp$, và vì sao @sec:elem-hyperbolic tìm thấy cùng các đẳng thức với các dấu khác.

Johann Heinrich Lambert chứng minh năm 1768 rằng $\pi$ là số vô tỉ. Ông khai triển hàm tang thành liên phân số và chỉ ra rằng $\tan x$ là số vô tỉ với mỗi số hữu tỉ $x \ne 0$; vì $\tan(\pi/4) = 1$, số $\pi/4$ không phải số hữu tỉ [@oconnor2004l]. Chứng minh ngắn của @thm:pi-irrational là của Ivan Niven, người công bố nó trên một trang giấy năm 1947 [@niven1947]. Chứng minh $e$ là số vô tỉ ở @prop:e-irrational có từ Euler và Fourier. Hermite chứng minh năm 1873 rằng $e$ là số siêu việt, và Lindemann chứng minh năm 1882 rằng $\pi$ là số siêu việt: không số nào trong hai số đó là nghiệm của một đa thức có hệ số nguyên.

## Đi tiếp từ đây

Chương 17 gặp lại $\exp$, $\sin$ và $\cos$ như các nghiệm của các phương trình vi phân $y' = ky$ và $y'' = -y$, và @exr:elem-exp-unique là trường hợp đầu tiên của định lý về tính duy nhất trong chương đó. Tích phân $\pi = 4\int_0^1 dt/(1 + t^2)$ là một bài kiểm tra cho các phương pháp tính gần đúng tích phân ở các chương sau, và công thức Machin (@alg:machin) tính $\pi$ đến một nghìn chữ số từ chuỗi của arctang. N2, Chương 3 định nghĩa độ dài của một đường cong và chứng minh rằng cung của đường tròn đơn vị từ $(1, 0)$ đến $(\cos t, \sin t)$ có độ dài $t$, nên $\pi$ bằng nửa độ dài của đường tròn. Hàm mũ phức, và cùng với nó $e^{ix} = \cos x + i \sin x$, xuất hiện trong tập sách về giải tích phức, nơi $\exp$, $\sin$ và $\cos$ có cùng chuỗi như ở đây.

## Sách khác

Rudin [@rudin1976, Chương 8] xây dựng $\exp$, $\ln$, $\sin$ và $\cos$ từ chuỗi lũy thừa như chương này, nhưng dùng số phức ngay từ đầu, nên một chuỗi cho tất cả các hàm đó. Spivak [@spivak2008, Chương 15 đến 20] đi theo hướng ngược lại. Ông định nghĩa $\pi$ và các hàm lượng giác qua diện tích và tích phân, $\ln$ là một tích phân, và $\exp$ là hàm ngược của nó. Ông chứng minh $\pi$ và $e$ là số vô tỉ ở Chương 16 và Chương 20. Hairer và Wanner [@hairer2008] đi theo lịch sử, với các chuỗi của Euler và Madhava và nhiều bảng số. Abbott [@abbott2015] trình bày chuỗi lũy thừa cẩn thận và để nhiều hàm trong số này cho phần bài tập.
