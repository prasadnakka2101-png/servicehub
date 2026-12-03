// ServiceHub Main JavaScript

document.addEventListener("DOMContentLoaded", function() {
    // Add confirmation prompt to delete/cancel actions
    const destructiveLinks = document.querySelectorAll("a[href*='cancel'], a[href*='delete']");
    destructiveLinks.forEach(link => {
        link.addEventListener("click", function(event) {
            if (!confirm("Are you sure you want to proceed with this action?")) {
                event.preventDefault();
            }
        });
    });
});