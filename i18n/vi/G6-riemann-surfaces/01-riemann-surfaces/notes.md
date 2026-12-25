---
title: Ghi chú
source: content/G6-riemann-surfaces/01-riemann-surfaces/notes.md
source_hash: "ab2e8ab8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Riemann trải một hàm nhiều giá trị lên mặt phẳng trong luận án năm 1851 của ông [@riemann1851]. Mặt của ông nằm phía trên mặt phẳng $z$, với các lá gặp nhau tại các điểm rẽ nhánh. Trong công trình về các hàm Abel năm 1857 [@riemann1857], ông dựng các mặt của các hàm đại số theo cách này. Ông đếm các vết cắt làm cho mỗi mặt trở thành đơn liên, và giống xuất phát từ phép đếm đó. Với Riemann, mặt là một hình ảnh phía trên mặt phẳng. Weyl đưa ra định nghĩa trừu tượng bằng bản đồ trong cuốn sách năm 1913 của ông [@weyl1913], với cơ sở đếm được nằm trong các tiên đề. Năm 1925 Radó chứng minh rằng cơ sở đếm được suy ra từ các tiên đề còn lại [@rado1925], trong cùng bài báo mà ông tam giác phân mọi mặt.

Klein tìm ra đường bậc bốn của Mục 1.7 năm 1879, khi nghiên cứu phép biến đổi của các hàm eliptic cấp $7$ [@klein1879]. Ông chứng tỏ rằng nó có $168$ tự đẳng cấu và vẽ cách lát nó bằng các tam giác có các góc $\pi/2$, $\pi/3$ và $\pi/7$. Euler chứng minh đồng nhất thức @eq:rsurf-euler cho các hàm thuần nhất trong cuốn sách của ông về phép tính vi phân [@euler1755].

## Đi tiếp từ đây

Chương 2 đếm các điểm rẽ nhánh của một ánh xạ chỉnh hình, chứng minh công thức Riemann-Hurwitz và tìm giống của các mặt xuyên suốt còn lại. Chương đó cũng dựng mặt Riemann compact của mọi đa thức bất khả quy $F(x, y)$, và chứng tỏ rằng một đường cong xạ ảnh trơn là liên thông. Chương 8 chứng minh chiều ngược lại: mỗi mặt Riemann compact là mặt của một đa thức, và là một đường cong trơn trong một $\mathbb{P}^n$ nào đó. Các hình xuyến của Mục 1.3 trở lại trong Chương 7, nơi ta chứng tỏ rằng mỗi mặt giống $1$ là một hình xuyến. Chương 9 chứng minh định lý đơn trị hóa: mỗi mặt Riemann đơn liên là $\mathbb{P}^1$, $\mathbb{C}$ hoặc $\mathbb{D}$.

Trong Mathlib [@mathlib2026], một mặt Riemann là một không gian liên thông `M` với `ChartedSpace ℂ M` và `IsManifold 𝓘(ℂ) 1 M`, có các ánh xạ chuyển khả vi phức. Một ánh xạ chỉnh hình là `MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f`. Trên một đa tạp phức liên thông compact, một hàm như vậy là hằng, theo `MDifferentiable.exists_eq_const_of_compactSpace`, định lý mà @exr:rsurf-lean dùng, và theo `MDifferentiable.apply_eq_of_compactSpace`. Nguyên lý cực đại là `MDifferentiableOn.eqOn_of_isPreconnected_of_isMaxOn_norm`. Nửa mặt phẳng trên là `UpperHalfPlane`, một đa tạp phức mà trên đó phép bao hàm là chỉnh hình, `UpperHalfPlane.mdifferentiable_coe`. Mặt phẳng xạ ảnh là một trường hợp của `Projectivization`. Mặt cầu `OnePoint ℂ` chưa có cấu trúc phức trong Mathlib, và dạng chuẩn tắc địa phương cùng các định lý về đường cong phẳng của Mục 1.6 và 1.7 chưa có ở đó.

## Sách khác

Forster [@forster1981] bắt đầu từ các mặt của thác triển giải tích, như Mục 1.1, và chứng minh định lý Radó trong Mục 23 của ông. Miranda [@miranda1995] dựng phần lớn các ví dụ của ông từ các đường cong phẳng và bản đồ của chúng, như Mục 1.6 và 1.7. Donaldson [@donaldson2011] đi tới định lý đơn trị hóa bằng giải tích, theo con đường của Phần IV của cuốn sách này.
