function getTime(timeOfDay) {
    if (timeOfDay === "morning") {
        return "morning"
    }
    if (timeOfDay === "afternoon") {
        return "afternoon"
    }
    if (timeOfDay === "evening") {
        return "evening"
    }
}
function getGreeting(firstName, name, timeOfDay) {
    //get full name
    const fullName = firstName + " " + name;
    //get time of day
    const time = getTime(timeOfDay);
    //return full greeting
    return 'good ${time} ${fullName}.'
}