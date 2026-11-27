import { markup } from "@odoo/owl";
import { createElementWithContent } from "@web/core/utils/html";
import { patch } from "@web/core/utils/patch";
import { ResUsers } from "@mail/core/common/res_users_model";

/**
 * Same signature block as Odoo, without the "-- " separator line that the
 * composer puts above the signature.
 */
patch(ResUsers.prototype, {
    getSignatureBlock() {
        if (!this.signature) {
            return "";
        }
        const divElement = document.createElement("div");
        divElement.setAttribute("data-o-mail-quote", "1");
        divElement.append(...createElementWithContent("div", this.signature).childNodes);
        return markup(divElement.outerHTML);
    },
});
