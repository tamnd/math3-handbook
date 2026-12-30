---
title: "Không gian paracompact và định lý Stone"
source: content/G27-dimension-and-continua/02-paracompact-spaces/index.md
source_hash: "7d0cedb2"
translator: agent
reviewed_by: ""
---

Một không gian compact cho phép thay mỗi phủ mở bằng một phủ hữu hạn. Một không gian paracompact cho phép thay nó bằng một phủ hữu hạn địa phương, và với một không gian Hausdorff thì điều đó đủ để có các phân hoạch đơn vị. Phân hoạch đơn vị dán các ánh xạ địa phương thành một ánh xạ, nên các không gian paracompact là môi trường tự nhiên của các ánh xạ từ một không gian vào một đa diện.

Đường thẳng dài không paracompact. Phủ của nó bởi các đoạn đầu không có phủ mịn hơn nào là một họ hữu hạn địa phương các tập mở (@fig:pcpt-opening).

::: figure fig:pcpt-opening {fig=g27-pcpt-opening width=0.95}
Đường thẳng dài $L$ và các tập mở $L_\alpha$ nằm dưới các điểm được đánh dấu $(\alpha, 0)$. Một phủ mịn hơn hữu hạn địa phương sẽ chỉ có hữu hạn tập gần các điểm này, mà hữu hạn tập $L_\alpha$ thì không phủ được $L$.
:::

Chương này chứng minh định lý Michael, định lý cho ta tính paracompact từ những phủ mịn hơn yếu hơn, và định lý Stone về phủ mịn hơn hình sao. Chương chỉ ra rằng tích với một không gian compact, các đa tạp và các phức CW là paracompact. Sau đó chương ánh xạ một không gian paracompact vào thần kinh của một phủ mở. Chương 4 dùng ánh xạ này để định nghĩa chiều bằng các phủ.

## Mục tiêu

Học xong chương này, bạn có thể:

- chỉ ra rằng đường thẳng dài và mặt phẳng Sorgenfrey không paracompact, và chỉ rõ phủ mở không thỏa điều kiện;
- chứng minh định lý Michael cho các không gian chính quy, và co một phủ mở hữu hạn điểm của một không gian chuẩn tắc;
- chứng minh rằng một không gian $T_1$ là paracompact và Hausdorff khi và chỉ khi mỗi phủ mở có một phủ mịn hơn hình sao mở;
- chứng minh rằng tích của một không gian paracompact và một không gian compact là paracompact;
- dựng thần kinh của một phủ và ánh xạ chính tắc vào thần kinh đó, và chứng minh rằng ánh xạ này liên tục đối với tôpô mêtric và đối với tôpô yếu;
- tính thần kinh của các phủ và đồng điều của chúng bằng gói Go `nerves`.

## Kiến thức cần có

Từ G1, bạn cần [[paracompact-space|không gian paracompact]], phủ mịn hơn và [[locally-finite-family|họ hữu hạn địa phương]] (@def:metz-paracompact, @def:metz-refinement, @lem:metz-closure-union), định lý Stone (@thm:metz-stone), định lý Dieudonné (@thm:metz-paracompact-normal) và [[partition-of-unity|phân hoạch đơn vị]] (@thm:metz-partition). Bạn cũng cần các không gian [[regular-space|chính quy]], [[normal-space|chuẩn tắc]] và [[lindelof-space|Lindelöf]] (@def:sax-regular, @def:sax-normal, @def:sax-lindelof), [[sorgenfrey-line|đường thẳng Sorgenfrey]] (@prop:sax-sorgenfrey), đường thẳng dài (@prop:metz-long-line) và bổ đề ống (@thm:tcpt-tube). Từ G5, bạn cần [[simplicial-complex|phức đơn hình]] (@def:shom-simplicial-complex), [[open-star|sao mở]] (@def:lef-star), [[cw-complex|phức CW]] (@def:cw-complex) và, cho một bài tập, [[simplicial-homology|đồng điều đơn hình]] (@def:shom-simplicial-homology). Từ F3, bạn cần [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn).
