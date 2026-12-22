---
title: "Đối đồng điều của đại số Lie và đối đồng điều Hochschild"
source: content/A10-homological-algebra/07-lie-hochschild/index.md
source_hash: "84bbea24"
translator: agent
reviewed_by: ""
---

Một thay đổi nhỏ của một tích có thể làm một đại số thay đổi ngay lập tức (@fig:lieh-opening). Với các đại số khác, không thay đổi nhỏ nào có ảnh hưởng. Một nhóm đối đồng điều phân biệt các trường hợp.

::: figure fig:lieh-opening {fig=a10-lieh-opening width=0.9}
Các không điểm của $x^2 - t$ với $t = 0$, một điểm kép, và với vài $t > 0$, hai điểm. Đại số $\mathbb{C}[x]/(x^2 - t)$ là $\mathbb{C} \times \mathbb{C}$ với mỗi $t \neq 0$.
:::

Chương này nghiên cứu $\operatorname{Ext}$ cho các đại số Lie và cho các đại số kết hợp. Ở các bậc thấp, cả hai lý thuyết đếm các phần tử bất biến, các phép suy dẫn và các mở rộng. Khi nhóm thứ hai là $0$, căn chẻ ra.

## Mục tiêu

Sau chương này, bạn có thể:

- tính đối đồng điều của một đại số Lie từ phức Chevalley-Eilenberg;
- đọc $H^1$ như các phép suy dẫn và $H^2$ như các mở rộng abel;
- chứng minh các bổ đề Whitehead cho $\mathfrak{sl}_2$, và suy ra tính hoàn toàn khả quy từ chúng;
- tính đối đồng điều Hochschild từ phức bar hoặc từ một giải thức nhỏ hơn;
- phân loại các biến dạng cấp một bằng $HH^2$, và tìm cản trở trong $HH^3$;
- tính đồng điều Hochschild của một vành đa thức dưới dạng các dạng vi phân.

## Kiến thức cần có

Bạn cần dãy khớp dài (@thm:lexh-long-exact), phép so sánh các giải thức (@thm:resl-comparison), $\operatorname{Ext}$ và $\operatorname{Tor}$ (@def:exto-ext, @def:exto-tor), và [[koszul-complex|phức Koszul]] của một dãy chính quy (@thm:exto-koszul-regular). Từ A6 ta dùng đại số tensor và đại số ngoài (@def:talg-tensor-algebra, @thm:talg-exterior-basis), các vành nửa đơn và căn (@cor:artw-closed, @thm:jrad-artinian-nilpotent). Mục cuối dành cho người đọc A9.
