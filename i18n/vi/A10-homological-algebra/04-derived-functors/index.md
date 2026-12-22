---
title: "Hàm tử dẫn xuất"
source: content/A10-homological-algebra/04-derived-functors/index.md
source_hash: "a92c7a3f"
translator: agent
reviewed_by: ""
---

Nhóm $C_2$ có hai phần tử tác động lên $\mathbb{Z}$ bằng dấu: phần tử sinh của nó gửi $n$ đến $-n$. Tác động này tương thích với dãy khớp $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$. Bây giờ chỉ giữ lại các phần tử mà nhóm giữ bất động. Trong $\mathbb{Z}$ chỉ có $0$, còn trong $\mathbb{Z}/2$ là mọi phần tử. Vậy lớp bất động $1$ trong $\mathbb{Z}/2$ không là ảnh của một số nguyên bất động, như @fig:drvf-opening cho thấy. Một phần tử bị mất. Nó sống trong nhóm nào?

::: figure fig:drvf-opening {fig=a10-drvf-opening width=0.95}
Tác động dấu trên $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$, với phép phản xạ được vẽ bằng các cung. Các phần tử bất động có màu. Lớp $1$ là bất động, nhưng các phần tử nâng của nó là các số nguyên lẻ, và phép phản xạ dời mọi số đó.
:::

Một hàm tử khớp trái $F$ biến một dãy khớp ngắn thành một dãy khớp ở mọi chỗ trừ đầu bên phải. Chương này kéo dài dãy sang phải bằng các hàm tử mới $R^1F, R^2F, \dots$, là các hàm tử dẫn xuất của $F$. Ta tìm chúng bằng một cách làm: thay vật bằng một giải thức nội xạ, áp dụng $F$, và lấy đối đồng điều. Sau đó ta chỉ ra rằng không có lựa chọn nào khác, và rằng các giải thức dễ hơn cũng dùng được. Hai hàm tử chiếm nửa sau của chương. Giới hạn của một tháp có một hàm tử dẫn xuất. Các lát cắt toàn cục của một bó có cả một dãy hàm tử dẫn xuất, và dãy này là đối đồng điều của không gian.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa các hàm tử dẫn xuất của một hàm tử khớp trái hoặc khớp phải, và viết các dãy khớp dài của chúng;
- nhận ra các hàm tử dẫn xuất nhờ định lý về các $\delta$-hàm tử xóa được;
- tính bằng các giải thức acyclic, và dịch chuyển số chiều;
- tìm giới hạn và giới hạn dẫn xuất của một tháp, và dùng điều kiện Mittag-Leffler cùng dãy khớp Milnor;
- định nghĩa đối đồng điều của một bó, và tính nó bằng các bó nhão và bằng hai dãy Mayer-Vietoris;
- chứng minh rằng một khoảng không có đối đồng điều bậc cao, và tìm đối đồng điều của đường tròn.

## Kiến thức cần có

Từ Chương 2, bạn cần [[long-exact-cohomology-sequence|dãy khớp dài đối đồng điều]] và [[cone-of-morphism|nón]], và từ Chương 3, các [[injective-resolution|giải thức nội xạ]], định lý so sánh và bổ đề móng ngựa. Với @sec:drvf-sheaf và các mục sau nó, bạn cần F6, Chương 12: các bó và các thớ của chúng (@def:shv-sheaf, @def:shv-stalk), phạm trù abel các bó nhóm abel (@thm:shv-abelian), và ảnh trực tiếp cùng ảnh ngược (@def:shv-images).
