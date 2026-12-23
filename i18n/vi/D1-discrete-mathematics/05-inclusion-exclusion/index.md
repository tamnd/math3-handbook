---
title: Nguyên lý bao hàm và loại trừ
source: content/D1-discrete-mathematics/05-inclusion-exclusion/index.md
source_hash: "a634c198"
translator: agent
reviewed_by: ""
---

Một lớp có 30 học sinh. Trong đó 18 em học tiếng Pháp và 15 em học tiếng Đức. Có bao nhiêu em không học ngoại ngữ nào? Tổng $18 + 15 = 33$ lớn hơn cả sĩ số của lớp, nên nó phải đếm một số học sinh hai lần: đó là các em học cả hai thứ tiếng. Nếu có 8 em học cả hai, thì $33 - 8 = 25$ em học ít nhất một ngoại ngữ, và $30 - 25 = 5$ em không học ngoại ngữ nào.

::: figure fig:ie-venn-two {fig=d1-venn-two width=0.75}
Lớp 30 học sinh là một hình chữ nhật, các tập $F$ (tiếng Pháp) và $G$ (tiếng Đức) là các hình tròn. Tổng $\lvert F \rvert + \lvert G \rvert = 18 + 15$ đếm 8 học sinh ở phần giữa hai lần, mỗi lần trong một hình tròn.
:::

@fig:ie-venn-two minh họa phép đếm này. Trước hết ta bao hàm từng tập, rồi loại trừ phần đã đếm hai lần. Với ba tập trở lên, ý tưởng đó vẫn tiếp tục: bao hàm, loại trừ, rồi lại bao hàm, với các dấu đan xen nhau. Chương này biến ý tưởng đó thành một nguyên lý duy nhất, chứng minh nó bằng một phép đếm ngắn, và dùng nó để trả lời bốn câu hỏi kinh điển. Có bao nhiêu cách trả $n$ chiếc mũ cho $n$ người chủ sao cho không ai nhận lại mũ của mình? Có bao nhiêu toàn ánh từ một tập $n$ phần tử lên một tập $k$ phần tử? Có bao nhiêu số không vượt quá $n$ không có thừa số chung nào với $n$? Và đáp số tốt đến đâu khi ta dừng tổng đan dấu sớm?

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm số phần tử của hợp của hai hoặc ba tập, và của phần nằm ngoài chúng trong một tập;
- phát biểu nguyên lý bao hàm và loại trừ cho $n$ tập và chứng minh nó bằng cách đếm số lần mỗi phần tử được đếm;
- đếm các hoán vị không điểm bất động, và thấy vì sao tỉ lệ của chúng trong tất cả các hoán vị gần với $1/e$;
- đếm các toàn ánh từ một tập $n$ phần tử lên một tập $k$ phần tử, và từ đó tìm ra một công thức cho các số Stirling loại hai;
- chứng minh công thức tích cho hàm phi Euler, và tính các giá trị của nó tới $n$ bằng một cái sàng;
- chặn trên và chặn dưới một số đếm bằng các số hạng đầu của tổng đan dấu.

## Kiến thức cần có

Bạn cần Chương 1 và Chương 2: [[sum-rule|quy tắc cộng]], [[double-counting|đếm bằng hai cách]], số đếm $n^k$ của các hàm, số đếm $n!$ của các [[permutation|hoán vị]] và các [[combination|tập con $k$ phần tử]] của một tập $n$ phần tử. Từ F1, bạn cần [[union|hợp]], [[intersection|giao]] và [[complement|phần bù]] của các tập, các hàm [[surjective]], cùng các [[binomial-coefficient|hệ số nhị thức]] và định lý nhị thức của F1 Chương 7. Bạn cũng cần [[greatest-common-divisor|ước chung lớn nhất]] của F1 Chương 8, các [[prime|số nguyên tố]] và [[euler-phi|hàm phi Euler]] của F1 Chương 9. Mục 3 kết thúc bằng một mục Liên kết tới N1 có dùng số $e$; phần còn lại của chương không cần đến nó.
