---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/03-concentration/notes.md
source_hash: "6ced1919"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Lévy nhận ra một hệ quả của định lý đẳng chu trên mặt cầu. Trong số chiều cao, một hàm $1$-Lipschitz gần như hằng số, trừ trên một tập có độ đo nhỏ [@levy1951]. Erhard Schmidt chứng minh định lý đẳng chu trên mặt cầu trong mọi số chiều [@schmidt1948].

Aryeh Dvoretzky chứng minh rằng mỗi vật thể lồi có số chiều cao có những lát cắt gần với một ellipsoid [@dvoretzky1961b]. Vitali Milman đưa ra một chứng minh mới vào năm 1971 [@milman1971]. Ông lấy một lát cắt ngẫu nhiên và dùng nhận xét của Lévy để chứng tỏ chuẩn gần như hằng số trên lát cắt đó.

Christer Borell, và một cách độc lập Vladimir Sudakov cùng Boris Tsirelson, chứng minh bất đẳng thức đẳng chu trong không gian Gauss [@borell1975; @sudakovtsirelson1974]. Chứng minh của @thm:cms-gauss bằng phép quay hai bản sao độc lập là của Bernard Maurey và Gilles Pisier. Chứng minh này có trong bài giảng của Pisier [@pisier1986]. Chứng minh của định lý đẳng chu trong @exr:cms-two-point dựa theo Yoav Benyamini [@benyamini1984].

William Johnson và Joram Lindenstrauss cần @cor:cms-few-dimensions cho một bài toán về mở rộng các hàm Lipschitz [@johnson1984]. Ánh xạ của họ là một phép chiếu ngẫu nhiên, và chứng minh của họ dùng sự tập trung trên mặt cầu.

## Đi tiếp từ đây

Chương 4 xét các hàm lồi trên hình lập phương với khoảng cách Euclid. Chương 5 chứng minh bất đẳng thức Gauss với số mũ tốt nhất $\frac{t^2}{2L^2}$.

## Sách khác

Sách của Michel Ledoux còn trình bày các không gian có độ cong dương và các không gian tích [@ledoux2001, Chương 1 và 2]. Sách của Roman Vershynin trình bày mặt cầu trước rồi đến không gian Gauss, cả hai đều bằng phương pháp đẳng chu [@vershynin2018, Chương 5].

## Lean

Mathlib có định lý Fernique với tên `ProbabilityTheory.IsGaussian.exists_integrable_exp_sq` [@mathlib2026]. Định lý này nói rằng $e^{a\lvert g \rvert^2}$ khả tích với một $a > 0$ nào đó, nhưng cận của nó phụ thuộc vào phân phối. Chúng tôi không tìm thấy ở đó bất đẳng thức tập trung nào cho các hàm Lipschitz, và cũng không tìm thấy định lý đẳng chu nào. Chúng tôi dự định viết chứng minh của @prop:cms-equivalence và @lem:cms-median-mean trong `Math3/P8/Ch03Concentration.lean`. @exr:cms-lean-direction chứng minh bước nói về các hướng trong chứng minh của @thm:cms-sphere.
