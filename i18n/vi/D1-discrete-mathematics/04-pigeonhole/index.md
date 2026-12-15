---
title: Nguyên lý chuồng bồ câu
source: content/D1-discrete-mathematics/04-pigeonhole/index.md
source_hash: "b6883bce"
translator: agent
reviewed_by: ""
---

Bỏ năm lá thư vào bốn hộp thư. Dù bạn bỏ thế nào, cũng có một hộp thư nhận hai lá. Đó là nguyên lý chuồng bồ câu, mà ta đã gặp ở F1 Chương 10 dưới dạng sự kiện: không có hàm nào từ một tập hữu hạn lớn hơn tới một tập nhỏ hơn là đơn ánh. Phát biểu thì dễ, nhưng cách dùng nó thì không. Nguyên lý chứng minh rằng một thứ tồn tại mà không cho biết nó ở đâu, và phần khó của mỗi chứng minh là chọn các hộp.

::: figure fig:pigeons {fig=d1-pigeons width=0.65}
Năm vật được xếp vào bốn hộp. Dù các mũi tên ra sao, cũng có một hộp nhận ít nhất hai vật; ở đây đó là hộp $C$, nhận các vật 3 và 4.
:::

@fig:pigeons minh họa trường hợp nhỏ nhất đáng quan tâm. Mục 1 phát biểu lại nguyên lý và chứng minh nó từ quy tắc cộng. Mục 2 đưa ra dạng tổng quát: khi $m$ vật được xếp vào $n$ hộp, có một hộp nhận ít nhất $m/n$ vật, làm tròn lên. Mục 3 tập hợp các ứng dụng kinh điển, từ tổng các số nguyên đến các điểm trong một hình vuông. Mục 4 chứng minh định lý xấp xỉ Dirichlet, cho biết các phân số có mẫu số nhỏ xấp xỉ một số thực tốt đến mức nào. Mục 5 chứng minh định lý Erdős-Szekeres: một dãy dài gồm các số phân biệt có một dãy con tăng dài hoặc một dãy con giảm dài. Một trò chơi bài có tên sắp xếp patience tìm ra dãy con tăng dài nhất. Mục 6 chuyển sang các tập vô hạn, ở đó nguyên lý trở thành bước đầu tiên của lý thuyết Ramsey, chủ đề của Chương 14.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh nguyên lý chuồng bồ câu và dạng tổng quát của nó với phần nguyên trên $\lceil m/n \rceil$, và chỉ ra rằng chặn này là tốt nhất;
- chọn các hộp cho một bài toán: số dư, phần lẻ, các hình vuông nhỏ, các khoảng;
- chứng minh định lý xấp xỉ Dirichlet và tìm các phân số tốt cho một số thực cho trước;
- chứng minh định lý Erdős-Szekeres bằng nhãn cặp và bằng sắp xếp patience, và đưa ra các ví dụ cho thấy định lý là tốt nhất;
- tìm một dãy con tăng dài nhất trong thời gian $O(N \log N)$ bằng sắp xếp patience;
- dùng nguyên lý chuồng bồ câu vô hạn để tìm các dãy con đơn điệu vô hạn.

## Kiến thức cần có

Bạn cần [[pigeonhole-principle|nguyên lý chuồng bồ câu]] của F1 Chương 10 và [[sum-rule|quy tắc cộng]] của Chương 1. Từ F1, bạn cần các hàm [[injective]], các [[finite-set|tập hữu hạn]] và [[infinite-set|tập vô hạn]], cùng số dư trong phép chia của F1 Chương 8. Mục 4 dùng phần nguyên $\lfloor x \rfloor$, số nguyên lớn nhất không vượt quá $x$, như ở F1 Chương 5, và các [[irrational-number|số vô tỉ]]. Mục 5 dùng các [[sequence|dãy]] và các dãy con của chúng; mục đó có định nghĩa dãy con.
