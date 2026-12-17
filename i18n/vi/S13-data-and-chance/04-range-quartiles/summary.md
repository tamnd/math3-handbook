---
title: Tóm tắt
source: content/S13-data-and-chance/04-range-quartiles/summary.md
source_hash: "521fc2a3"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, hai tuyến xe buýt có cùng thời gian muộn trung bình, 6 phút, nhưng thời gian muộn của tuyến B phân tán hơn nhiều. Một số đo xu thế trung tâm cần một số đo độ phân tán đi kèm.
- Khoảng biến thiên là giá trị lớn nhất trừ giá trị nhỏ nhất. Cộng một số vào mỗi giá trị không làm nó thay đổi, và nhân mỗi giá trị với một số dương $k$ thì nhân nó với $k$ (@prop:spr-range-shift). Một giá trị ngoại lai có thể làm khoảng biến thiên thay đổi rất nhiều.
- Tứ phân vị dưới $Q_1$ là số trung vị của nửa dưới của dữ liệu đã sắp xếp, và tứ phân vị trên $Q_3$ là số trung vị của nửa trên. Khi số giá trị là số lẻ, số trung vị không thuộc nửa nào. Các sách khác và máy tính cầm tay có thể dùng những quy tắc hơi khác.
- Giá trị nhỏ nhất, $Q_1$, số trung vị, $Q_3$ và giá trị lớn nhất được sắp theo thứ tự (@prop:spr-order). Khoảng một phần tư dữ liệu nằm trong mỗi phần của bốn phần.
- Khoảng tứ phân vị $Q_3 - Q_1$ là độ phân tán của nửa ở giữa. Với ít nhất 6 giá trị, một giá trị lớn nhất lớn hơn làm thay đổi khoảng biến thiên nhưng không làm thay đổi khoảng tứ phân vị (@prop:spr-iqr-resists).
- Độ lệch tuyệt đối trung bình là số trung bình cộng của các khoảng cách từ các giá trị đến số trung bình cộng của chúng. Nó bằng 0 khi và chỉ khi tất cả các giá trị bằng nhau, và nó không bao giờ lớn hơn khoảng biến thiên (@prop:spr-mad-zero). Các hiệu giữ nguyên dấu luôn có tổng bằng 0, nên chúng không đo được gì.
- Hãy dùng số trung vị cùng khoảng tứ phân vị cho dữ liệu lệch hoặc dữ liệu có giá trị ngoại lai, và số trung bình cộng cùng độ lệch tuyệt đối trung bình cho dữ liệu không có giá trị ngoại lai.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Q_1$ | tứ phân vị dưới, số trung vị của nửa dưới của dữ liệu đã sắp xếp | @sec:spr-quartiles |
| $Q_3$ | tứ phân vị trên, số trung vị của nửa trên của dữ liệu đã sắp xếp | @sec:spr-quartiles |
