---
title: Khoảng cách trung bình đến số trung bình cộng
source: content/S13-data-and-chance/04-range-quartiles/04-spr-mad.md
source_hash: "84858b7f"
translator: agent
reviewed_by: ""
---

Khoảng biến thiên dùng hai giá trị, và khoảng tứ phân vị dùng nửa ở giữa. Mai muốn có một số đo độ phân tán dùng mọi giá trị. Ý tưởng của bạn ấy là đo xem mỗi giá trị cách số trung bình cộng bao xa, rồi lấy số trung bình cộng của các khoảng cách này. @fig:spr-mad cho thấy các khoảng cách của hai nhóm nhỏ có cùng số trung bình cộng, 6.

::: figure fig:spr-mad {fig=s13-spr-mad width=1}
Khoảng cách của mỗi giá trị đến số trung bình cộng 6. Nhóm A có các khoảng cách 2, 1, 0, 1, 2, và số trung bình cộng của chúng là 1.2. Nhóm B có các khoảng cách 4, 3, 0, 3, 4, và số trung bình cộng của chúng là 2.8.
:::

## Khoảng cách đến số trung bình cộng

::: definition def:spr-mad (Độ lệch tuyệt đối trung bình) {lean="none: the school name for the mean of the distances of the data values from their mean"}
Khoảng cách từ một giá trị $x$ đến số trung bình cộng $m$ là $x - m$ khi $x \geq m$, và $m - x$ khi $x < m$. **Độ lệch tuyệt đối trung bình** của dữ liệu định lượng là số trung bình cộng của các khoảng cách từ tất cả các giá trị đến số trung bình cộng của dữ liệu.
:::

Một khoảng cách không bao giờ âm. Từ “tuyệt đối” nói rằng ta bỏ dấu đi: một giá trị nhỏ hơn số trung bình cộng 3 đơn vị và một giá trị lớn hơn nó 3 đơn vị đều ở khoảng cách 3.

::: example ex:spr-mad-buses (Các tuyến xe buýt)
Tìm độ lệch tuyệt đối trung bình của thời gian muộn của tuyến A và của tuyến B.

Bước 1. Cả hai số trung bình cộng đều là 6.

Bước 2. Tuyến A: 5, 5, 6, 6, 6, 6, 6, 7, 7. Các khoảng cách là 1, 1, 0, 0, 0, 0, 0, 1, 1. Tổng của chúng là 4, và số trung bình cộng của chúng là $4 \div 9 \approx 0.44$ phút.

Bước 3. Tuyến B: 1, 2, 4, 5, 6, 8, 8, 10, 10. Các khoảng cách là 5, 4, 2, 1, 0, 2, 2, 4, 4. Tổng của chúng là 24, và số trung bình cộng của chúng là $24 \div 9 \approx 2.67$ phút.

Bước 4. Vào một ngày bình thường, một xe buýt của tuyến A lệch khỏi thời gian muộn trung bình của nó chưa đến nửa phút, còn một xe buýt của tuyến B lệch hơn 2.5 phút.
:::

::: example ex:spr-not-signed (Một phản ví dụ: các hiệu giữ nguyên dấu)
Sam lấy các hiệu $x - m$ giữ nguyên dấu của chúng. Với nhóm A, chúng là $-2, -1, 0, 1, 2$, và số trung bình cộng của chúng là 0. Với nhóm B, chúng là $-4, -3, 0, 3, 4$, và số trung bình cộng của chúng cũng là 0. Đây không phải một số đo độ phân tán. Như ta đã học ở S8, các giá trị trên số trung bình cộng cân bằng với các giá trị dưới nó, nên các hiệu này luôn có tổng bằng 0.
:::

::: proposition prop:spr-mad-zero (Khi nào độ lệch tuyệt đối trung bình bằng 0)
Độ lệch tuyệt đối trung bình không bao giờ âm, và nó không bao giờ lớn hơn khoảng biến thiên. Nó bằng 0 khi và chỉ khi tất cả các giá trị dữ liệu bằng nhau.
:::

::: proof
Mỗi khoảng cách bằng 0 hoặc dương, nên số trung bình cộng của chúng bằng 0 hoặc dương. Số trung bình cộng nằm giữa giá trị nhỏ nhất và giá trị lớn nhất, nên khoảng cách từ một giá trị bất kỳ đến số trung bình cộng nhiều nhất là khoảng biến thiên. Số trung bình cộng của các số đều không vượt quá khoảng biến thiên thì cũng không vượt quá khoảng biến thiên.

Nếu tất cả các giá trị đều bằng $a$, thì số trung bình cộng là $a$, mọi khoảng cách đều bằng 0, và số trung bình cộng của chúng cũng vậy. Theo chiều ngược lại, nếu số trung bình cộng của các khoảng cách bằng 0, thì tổng của chúng bằng 0. Một tổng của các số bằng 0 hoặc dương chỉ bằng 0 khi mỗi số đều bằng 0. Vậy mỗi giá trị ở khoảng cách 0 đến số trung bình cộng, và tất cả các giá trị đều bằng số trung bình cộng.
:::

## Số đo độ phân tán nào?

- Khoảng biến thiên tính nhanh, và nó cho thấy toàn bộ bề rộng của dữ liệu. Một giá trị ngoại lai có thể làm nó thay đổi rất nhiều.
- Khoảng tứ phân vị đi cùng số trung vị. Nó mô tả nửa ở giữa và vững trước các giá trị ngoại lai, nên nó phù hợp với dữ liệu lệch.
- Độ lệch tuyệt đối trung bình đi cùng số trung bình cộng. Nó dùng mọi giá trị, nên nó phù hợp với dữ liệu không có giá trị ngoại lai.

Ở các cuốn sách sau, bạn gặp độ lệch chuẩn, cũng đi cùng số trung bình cộng. Nó bình phương các hiệu thay vì bỏ dấu của chúng.

::: pitfall pit:spr-mad-median (Khoảng cách đến sai trung tâm)
Minh tìm các khoảng cách đến số trung vị thay vì số trung bình cộng. Với dữ liệu đối xứng, hai trung tâm trùng nhau, và các câu trả lời cũng vậy. Với dữ liệu lệch thì không. Độ lệch tuyệt đối trung bình đo các khoảng cách đến số trung bình cộng.
:::

::: check chk:spr-mad
1. Tìm độ lệch tuyệt đối trung bình của 3, 5, 7, 9, 11.
2. Tìm độ lệch tuyệt đối trung bình của 10, 10, 10, 10.
3. Hai nhóm có độ lệch tuyệt đối trung bình 1.5 và 4. Nhóm nào có các giá trị gần số trung bình cộng của nó hơn?
4. Vì sao ta không dùng số trung bình cộng của các hiệu $x - m$ giữ nguyên dấu?
:::
