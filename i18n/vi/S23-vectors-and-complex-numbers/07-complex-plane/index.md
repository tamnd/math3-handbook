---
title: Mặt phẳng phức
source: content/S23-vectors-and-complex-numbers/07-complex-plane/index.md
source_hash: "49c04643"
translator: agent
reviewed_by: ""
---

Trên trục số, phép nhân với $-1$ biến 2 thành $-2$, biến 3 thành $-3$, và biến mỗi số thành ảnh đối xứng của nó qua 0. Ta cũng có thể xem phép nhân này là phép quay nửa vòng của trục số quanh 0 (@fig:plane-opening (a)). Bây giờ ta tìm một số $i$ sao cho $i \cdot i = -1$. Nhân với $i$ hai lần phải là phép quay nửa vòng. Một nửa của phép quay nửa vòng là phép quay một phần tư vòng, và phép quay một phần tư vòng đưa 2 ra khỏi trục số, đến một điểm nằm phía trên 0 (@fig:plane-opening (b)). Vậy chỗ của $i$ không nằm trên trục số mà nằm trong mặt phẳng.

::: figure fig:plane-opening {fig=s23-plane-opening width=0.8}
(a) Phép nhân với $-1$ biến 2 thành $-2$: đó là phép quay nửa vòng quanh 0. (b) Nếu phép nhân với $i$ là phép quay một phần tư vòng thì hai lần quay như vậy cho phép quay nửa vòng, và $i \cdot i = -1$. Số $2i$ nằm ngoài trục số.
:::

Chương này biểu diễn mỗi số phức $a + bi$ bằng điểm $(a, b)$. Khi đó tổng của hai số phức là tổng của hai vectơ, môđun $|z|$ là một khoảng cách, và số phức liên hợp là một ảnh đối xứng. Đường tròn và các tập điểm khác có những phương trình ngắn gọn theo $z$. Cuối chương, ta chứng minh ý tưởng của hình vẽ trên: phép nhân với $i$ là phép quay một phần tư vòng.

## Mục tiêu

Học xong chương này, bạn có thể:

1. biểu diễn số phức bằng điểm và bằng mũi tên, cộng và trừ chúng bằng quy tắc hình bình hành;
2. tính môđun của một số phức và khoảng cách giữa hai điểm, và dùng các quy tắc $|zw| = |z|\,|w|$ và $|z + w| \le |z| + |w|$;
3. mô tả đường tròn, hình tròn và các miền khác bằng phương trình và bất phương trình theo $z$;
4. hiểu số phức liên hợp và số đối là các phép đối xứng và phép quay nửa vòng, và hiểu phép nhân với $i$ là phép quay một phần tư vòng.

## Kiến thức cần có

Bạn cần Chương 6: số phức, các phép tính với số phức và số phức liên hợp. Từ Chương 1 đến Chương 3, bạn cần quy tắc hình bình hành, vectơ theo thành phần, công thức khoảng cách và phép quay $(a, b) \mapsto (-b, a)$ một góc $90^\circ$. Từ các tập trước, bạn cần phương trình đường tròn $(x - p)^2 + (y - q)^2 = r^2$.

::: note {for=teachers}
Chương này nối hai nửa của tập sách. Phần lớn nội dung là một phép “dịch”: tổng của các số phức là tổng của các vectơ, và môđun là độ dài của một vectơ. Học sinh nhận ra điều này sớm sẽ phải học ít điều mới hơn. Các lỗi thường gặp là $|3 + 4i| = \sqrt{9 - 16}$ (@pit:plane-modulus-i), sai dấu của tâm đường tròn, chẳng hạn với $|z + 1 - 2i| = 1$ (@pit:plane-centre-sign), và tính tích của hai số phức theo từng phần (@pit:plane-product). Mệnh đề về phép nhân với $i$ ở Mục 4 chuẩn bị cho Chương 8, nơi mỗi phép nhân trở thành một phép quay kèm một phép co giãn.
:::
