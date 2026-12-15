---
title: "Đường thẳng song song và đường thẳng vuông góc"
source: content/S14-linear-functions/05-parallel-perpendicular/index.md
source_hash: "ab59b6f0"
translator: agent
reviewed_by: ""
---

Một người quy hoạch đô thị vẽ một khu phố mới của thị trấn trên một lưới ô vuông. @fig:ppl-opening cho thấy ba con phố của khu này. Hai con phố dài chạy cạnh nhau, và chúng không bao giờ được gặp nhau. Một con phố ngắn cắt cả hai con phố đó theo góc vuông, để các góc của các dãy nhà là góc vuông. Người quy hoạch viết phương trình của mỗi con phố: $y = \tfrac{1}{2}x + 1$ và $y = \tfrac{1}{2}x - 4$ cho các con phố dài, và $y = -2x + 6$ cho con phố ngắn. Cô ấy có thể nhìn các phương trình mà biết bản quy hoạch đúng hay không?

::: figure fig:ppl-opening {fig=s14-ppl-opening width=0.6}
Ba con phố trên một lưới ô vuông. Hai con phố dài $y = \tfrac{1}{2}x + 1$ và $y = \tfrac{1}{2}x - 4$ không bao giờ gặp nhau. Con phố ngắn $y = -2x + 6$ cắt cả hai con phố đó theo góc vuông, tại $(2, 2)$ và $(4, -2)$.
:::

Cô ấy có thể. Hai con phố dài có cùng hệ số góc $\tfrac{1}{2}$, và chương này chứng minh rằng hai đường thẳng khác nhau có cùng hệ số góc thì không bao giờ gặp nhau. Con phố ngắn có hệ số góc $-2$. Tích của $\tfrac{1}{2}$ và $-2$ là $-1$, và chương này chứng minh rằng hai đường thẳng có tích các hệ số góc bằng $-1$ thì gặp nhau theo một góc vuông. Vậy các hệ số góc cho ta biết khi nào các đường thẳng song song và khi nào chúng vuông góc. Với hai sự kiện này, ta có thể viết phương trình của các đường thẳng song song và vuông góc, và có thể kiểm tra các hình trên lưới, như hình chữ nhật và tam giác vuông, bằng các con số.

::: note {for=teachers}
Chương này chứng minh rằng hai đường thẳng khác nhau không thẳng đứng song song khi và chỉ khi chúng có cùng hệ số góc. Phép chứng minh giải phương trình $m_1 x + b_1 = m_2 x + b_2$. Sau đó nó quay một tam giác hệ số góc một góc vuông quanh một điểm, như trong S12, và chỉ ra rằng đường thẳng sau khi quay có hệ số góc $-\tfrac{1}{m}$. Điều này cho định lý: hai đường thẳng không thẳng đứng vuông góc khi và chỉ khi tích các hệ số góc của chúng bằng $-1$. Hai mục cuối viết các đường thẳng qua một điểm song song hoặc vuông góc với một đường thẳng cho trước, đường trung trực của một đoạn thẳng, và kiểm tra các hình trên lưới. Các lỗi hay gặp là một hệ số góc vuông góc giữ nguyên dấu, như 2 và $\tfrac{1}{2}$, hoặc đổi dấu nhưng không lật ngược, như 2 và $-2$. Người học cũng quên các đường thẳng đứng và nằm ngang, vốn không có tích các hệ số góc.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nhìn phương trình của hai đường thẳng mà quyết định chúng có song song hay không, và giải thích vì sao;
- tìm số đối của nghịch đảo của một số;
- nhìn hệ số góc của hai đường thẳng mà quyết định chúng có vuông góc hay không, và giải thích vì sao tích các hệ số góc bằng $-1$;
- viết phương trình của đường thẳng qua một điểm song song hoặc vuông góc với một đường thẳng cho trước;
- tìm đường trung trực của một đoạn thẳng;
- dùng hệ số góc để kiểm tra một hình trên lưới có phải là hình bình hành, hình chữ nhật hay tam giác vuông không.

## Trước khi bắt đầu

Từ Chương 2 đến Chương 4, bạn cần [[slope-of-line|hệ số góc]] của một đường thẳng, [[slope-intercept-form|dạng hệ số góc và tung độ gốc]] $y = mx + b$, và [[point-slope-form|dạng điểm và hệ số góc]] $y - y_1 = m(x - x_1)$. Từ S5, bạn cần số nghịch đảo của một phân số. Từ S12, bạn cần ba sự kiện hình học, mà ta nhắc lại bằng lời. Hai đường thẳng trong một mặt phẳng song song khi chúng không bao giờ gặp nhau, và vuông góc khi chúng gặp nhau theo một góc vuông (S12, Chương 1). Một phép quay quanh một điểm giữ nguyên độ dài và góc, và biến một hình thành một hình bằng nó (S12, Chương 4 và 5). Qua một điểm có đúng một đường thẳng vuông góc với một đường thẳng cho trước (S12, Chương 1 và 2).
