---
title: Hình nào phủ nhiều hơn?
source: content/S3-multiplying-and-dividing/09-counting-squares/01-which-covers-more.md
source_hash: "8a9cef0f"
translator: agent
reviewed_by: ""
---

Kim xếp hai hình bằng các viên gạch vuông cùng cỡ, như trong @fig:csq-cover. Hình (a) dài, còn hình (b) có một góc. Hình nào phủ nhiều mặt bàn hơn? Để biết, hãy đếm các viên gạch. Hình (a) có 9 viên, và hình (b) có 10 viên. Vậy hình (b) phủ nhiều hơn.

::: figure fig:csq-cover {fig=s3-csq-cover width=0.9}
Hai hình làm bằng các viên gạch cùng một cỡ: (a) 9 viên; (b) 10 viên.
:::

Không phải lúc nào bạn cũng đặt được một hình lên trên hình kia để so sánh. Nhưng bạn có thể phủ mỗi hình bằng các ô vuông cùng một cỡ, rồi đếm các ô vuông.

::: proposition prop:csq-compare (Đếm các ô vuông cùng một cỡ)
Để so sánh hai hình, hãy phủ mỗi hình bằng các ô vuông cùng cỡ, không có khe hở và không chồng lên nhau. Hình nào cần nhiều ô vuông hơn thì phủ nhiều hơn.
:::

::: proof (Vì sao lại như vậy)
Mỗi ô vuông phủ cùng một phần mặt bàn. Một hình có nhiều ô vuông hơn thì có nhiều phần bằng nhau như thế hơn, nên nó phủ nhiều hơn. Một khe hở sẽ để một phần của hình nằm ngoài số đếm, còn một chỗ chồng lên nhau sẽ đếm một phần hai lần.
:::

::: example ex:csq-floors (Hai sàn nhà)
Sàn bếp có 30 viên gạch vuông, và sàn phòng tắm có 24 viên gạch cùng cỡ. Sàn bếp lớn hơn, vì nó cần nhiều hơn 6 viên gạch.
:::

::: pitfall pit:csq-two-sizes (Ô vuông hai cỡ)
Ben phủ một cuốn sách bằng các ô vuông to và một cuốn sách khác bằng các ô vuông nhỏ. Bạn ấy đếm được 8 ô vuông to và 20 ô vuông nhỏ, và nói rằng cuốn sách thứ hai lớn hơn. Đó không phải là một phép thử công bằng. Một ô vuông nhỏ phủ ít hơn một ô vuông to. Hãy dùng các ô vuông cùng một cỡ cho cả hai cuốn sách.
:::

::: check chk:csq-cover
1. Một hình có 12 ô vuông, và một hình khác có 15 ô vuông cùng cỡ. Hình nào phủ nhiều hơn?
2. Vẽ hai hình khác nhau, mỗi hình 5 ô vuông, trên giấy kẻ ô vuông. Có hình nào phủ nhiều hơn hình kia không?
3. Vì sao giữa các ô vuông không được có khe hở?
:::
