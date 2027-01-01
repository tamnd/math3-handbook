---
title: "Các chiều quy nạp và nơi chúng trùng nhau"
source: content/G27-dimension-and-continua/05-inductive-dimensions/index.md
source_hash: "7273e858"
translator: agent
reviewed_by: ""
---

Một điểm trên một đường cong bị hai điểm cắt rời khỏi phần còn lại, còn một điểm của mặt phẳng bị một đường tròn cắt rời. Các chiều quy nạp biến nhận xét này thành một định nghĩa: một không gian có chiều không quá $n$ khi các lân cận nhỏ có biên với chiều không quá $n - 1$ (@fig:indd-opening).

::: figure fig:indd-opening {fig=g27-indd-opening width=0.95}
Bên trái là một đường cong và một điểm $x$ trên nó. Một cung mở nhỏ quanh $x$ có hai điểm biên. Bên phải, một đĩa mở nhỏ quanh một điểm của mặt phẳng có biên là một đường tròn.
:::

Chương này định nghĩa chiều quy nạp nhỏ $\operatorname{ind}$ và chiều quy nạp lớn $\operatorname{Ind}$, nghiên cứu các không gian 0 chiều, và chứng minh định lý tổng cùng định lý phân tích. Kết quả chính của chương nói rằng $\operatorname{ind}$, $\operatorname{Ind}$ và chiều phủ $\dim$ của Chương 4 trùng nhau trên các không gian mêtric khả li.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính $\operatorname{ind}$ của các không gian đơn giản từ biên của các lân cận, và chỉ ra rằng tập các số hữu tỉ, tập các số vô tỉ và tập Cantor là 0 chiều;
- nhúng mỗi không gian mêtric khả li 0 chiều vào tập Cantor, và nhận ra tập Cantor nhờ định lý Brouwer;
- chứng minh rằng không gian Erdős hoàn toàn không liên thông và có chiều $1$;
- chứng minh định lý tổng, và viết một không gian có chiều $n$ thành hợp của $n + 1$ mảnh 0 chiều;
- chứng minh rằng $\operatorname{ind} = \operatorname{Ind} = \dim$ với các không gian mêtric khả li, và nói rõ tính khả li được dùng ở đâu.

## Kiến thức cần có

Từ Chương 4, bạn cần chiều phủ (@def:covd-order, @def:covd-dim) và đặc trưng của nó qua các vách ngăn (@thm:covd-partitions). Từ Chương 3, bạn cần [[compactification|compact hóa]] (@def:stch-compactification). Từ G1, bạn cần [[regular-space|không gian chính quy]] và [[normal-space|không gian chuẩn tắc]] (@def:sax-regular, @def:sax-normal), [[lindelof-space|không gian Lindelöf]] và không gian thỏa tiên đề đếm được thứ hai (@thm:sax-second-countable, @thm:sax-lindelof-normal), [[cantor-cube|khối lập phương Cantor]] (@thm:tych-cantor-cube), định lý mêtric hóa Urysohn (@thm:metz-urysohn) và [[sorgenfrey-line|đường thẳng Sorgenfrey]] (@ex:tsp-sorgenfrey, @prop:sax-sorgenfrey-plane). Từ N3, bạn cần [[cantor-set|tập Cantor]] (@thm:cpt-cantor-set), các không gian [[totally-disconnected|hoàn toàn không liên thông]] (@def:mcon-totally-disconnected), [[completion|bổ sung đầy đủ]] của một không gian mêtric (@thm:cmpl-completion-exists), [[lebesgue-number|số Lebesgue]] (@thm:cpt-lebesgue-number) và định lý phạm trù Baire (@thm:baire-category).
