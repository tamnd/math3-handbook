---
title: "Mô tả một phân phối"
source: content/S22-statistics/02-distributions/index.md
source_hash: "1efa035d"
translator: agent
reviewed_by: ""
---

Old Faithful là một mạch nước phun ở Vườn quốc gia Yellowstone, Hoa Kỳ. Nó phun nước nóng lên cao, hết lần này đến lần khác, và nhiều du khách chờ để được xem. Từ ngày 1 đến ngày 15 tháng 8 năm 1985, các nhà khoa học ghi lại thời gian từ mỗi lần phun đến lần phun kế tiếp, tổng cộng 299 lần phun [@azzalini1990]. Trung bình của 299 thời gian chờ là 72.3 phút. Vậy một du khách có nên chờ khoảng 72 phút không?

::: figure fig:dst-opening {fig=s22-dst-opening width=1}
Thời gian chờ trước 299 lần phun của Old Faithful vào tháng 8 năm 1985, tính bằng phút [@azzalini1990]. Diện tích của mỗi cột là phần trăm số lần chờ thuộc lớp của nó. Đường nét đứt là trung bình.
:::

@fig:dst-opening trả lời là không. Các thời gian chờ tạo thành hai nhóm: những lần chờ ngắn khoảng 50 đến 55 phút và những lần chờ dài khoảng 75 đến 90 phút. Trung bình nằm giữa hai nhóm, ở chỗ các thời gian chờ thưa hơn. Một con số duy nhất không thể mô tả dữ liệu này. Trước hết ta phải nhìn cả phân phối: những giá trị nào xuất hiện, và xuất hiện thường xuyên đến mức nào. Trong chương này ta học cách vẽ một phân phối sao cho diện tích biểu thị phần trăm, cách mô tả hình dạng của nó, và cách chọn một con số cho trung tâm của nó phù hợp với hình dạng đó.

::: note {for=teachers}
Phần lớn chương này đã quen thuộc từ S13 qua lời và hình. Phần mới là thang mật độ, ký hiệu tổng cho trung bình, và các chứng minh. Trung bình là điểm cân bằng vì các độ lệch có tổng bằng 0, và trung vị làm tổng các khoảng cách nhỏ nhất. Mọi dữ liệu trong các hình đều là thật, trừ @fig:dst-shapes, và chương trình vẽ các hình tính mọi con số. Một thói quen hữu ích: trước mọi phép tính, hãy yêu cầu học sinh vẽ biểu đồ tần số ghép nhóm và nói bằng lời những gì các em thấy.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. đọc ra phân phối của một biến từ một bảng tần số, và cho biết tần số tương đối của mỗi lớp;
2. vẽ một biểu đồ tần số ghép nhóm theo thang mật độ, kể cả với các lớp có độ rộng không bằng nhau, và đọc phần trăm từ đó dưới dạng diện tích;
3. mô tả hình dạng của một phân phối: các đỉnh, tính đối xứng hoặc độ lệch, và các giá trị ngoại lai của nó;
4. viết trung bình bằng ký hiệu $\Sigma$, chứng minh rằng các độ lệch so với trung bình có tổng bằng 0, và tính một trung bình có trọng số;
5. chọn giữa trung bình và trung vị, và chứng minh rằng trung vị làm tổng các khoảng cách đến dữ liệu nhỏ nhất.

## Bạn cần gì

Từ S13, bạn cần dữ liệu [[categorical-data|định tính]] và [[numerical-data|định lượng]], [[relative-frequency|tần số tương đối]], [[histogram|biểu đồ tần số ghép nhóm]] (@def:dph-histogram), dữ liệu [[symmetric-data|đối xứng]] và [[skewed-data|lệch]] (@def:dph-symmetric), [[data-median|số trung vị]] (@def:mid-median) và [[outlier|giá trị ngoại lai]]. Từ S20, bạn cần [[sigma-notation|ký hiệu tổng sigma]] (@def:sig-sigma) và các quy tắc của nó. Chương 1 giải thích dữ liệu tốt đến từ đâu.
